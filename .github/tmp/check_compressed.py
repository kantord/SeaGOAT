"""Temporary: compare the compressed and the normal model on this machine."""

import ast
import hashlib
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import werkzeug

from seagoat import _native
from seagoat.embeddings import FastEmbedEmbeddingFunction

THREADS = 2


def cpu():
    if sys.platform == "linux":
        out = subprocess.check_output(["lscpu"], text=True)
        name = [x.split(":")[1].strip() for x in out.splitlines() if "Model name" in x]
        flags = [x for x in ("avx2", "avx512f", "avx512_vnni", "avx_vnni", "asimddp", "i8mm") if x in out.split()]
        return f"{name} {flags}"
    if sys.platform == "darwin":
        return subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip()
    return platform.processor()


def load(root):
    files, functions = {}, []
    for path in sorted(root.rglob("*.py"))[:: 2 if root.name == "werkzeug" else 1]:
        source = path.read_text(encoding="utf-8")
        name, lines, hidden = path.relative_to(root.parent).as_posix(), source.splitlines(), set()
        for node in ast.walk(ast.parse(source)):
            is_function = isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            question = None
            if (is_function or isinstance(node, (ast.ClassDef, ast.Module))) and (doc := ast.get_docstring(node)):
                hidden |= set(range(node.body[0].lineno, node.body[0].end_lineno + 1))
                question = doc.split(". ")[0].replace("\n", " ")
            if is_function:
                functions.append((name, node.lineno, node.end_lineno, question))
        files[name] = ["" if i in hidden else x for i, x in enumerate(lines, 1)]
    return files, functions


def embed(model, texts):
    return np.concatenate([model(texts[i : i + 100]) for i in range(0, len(texts), 100)])


def quality(functions, chunks, queries, vectors):
    scores = queries @ vectors.T
    best = np.full((len(queries), len(functions)), -9.0)
    for k, (name, first, last, _) in enumerate(functions):
        found = [i for i, c in enumerate(chunks) if c[0] == name and c[1] <= last and c[2] >= first]
        if found:
            best[:, k] = scores[:, found].max(1)
    asked = [k for k, f in enumerate(functions) if f[3]]
    ranks = np.array([(best[q] > best[q, k]).sum() + 1 for q, k in enumerate(asked)])
    return f"top10={np.mean(ranks <= 10):.3f} top1={np.mean(ranks == 1):.3f} mrr={np.mean(1 / ranks):.3f}"


normal = FastEmbedEmbeddingFunction(providers=["CPUExecutionProvider"], threads=THREADS)
compressed = FastEmbedEmbeddingFunction(threads=THREADS)
models = {"normal": normal, "compressed": compressed}
print("CPU:", cpu(), "cores:", os.cpu_count())
for name, model in models.items():
    inner = model._model.model
    print(name, model._model.model_name, "token limit:", inner.tokenizer.truncation["max_length"])
for path in Path(os.environ["FASTEMBED_CACHE_PATH"]).rglob("*.onnx"):
    print(path.name, path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())

for root in (Path("seagoat"), Path(werkzeug.__file__).parent):
    files, functions = load(root)
    chunks = [
        (name, *chunk[:3])
        for name, lines in files.items()
        for chunk in _native.get_chunks(name, "o", lines, f"###\n    Filename: {name}\n")
    ]
    texts, questions = [c[3] for c in chunks], [f[3] for f in functions if f[3]]
    vectors, queries = {}, {}
    for name, model in models.items():
        embed(model, texts[:20])
        start = time.perf_counter()
        vectors[name] = embed(model, texts)
        speed = len(texts) / (time.perf_counter() - start)
        queries[name] = embed(model, questions)
        print(f"{root.name} {name}: {speed:.0f} chunks/s, {quality(functions, chunks, queries[name], vectors[name])}", flush=True)
    similarity = (vectors["normal"] * vectors["compressed"]).sum(1)
    print(f"{root.name} similarity: mean {similarity.mean():.3f}, lowest {similarity.min():.3f}")
    for q, v in (("compressed", "normal"), ("normal", "compressed")):
        print(f"{root.name} {q} query, {v} index: {quality(functions, chunks, queries[q], vectors[v])}")
