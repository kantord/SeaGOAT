# CHANGELOG


## [2.0.0](https://github.com/kantord/SeaGOAT/compare/v1.6.1...v2.0.0) - 2027-01-01

### Added

- global indexing scheduler across projects ([#1119](https://github.com/kantord/SeaGOAT/pull/1119))
- add SEAGOAT_CACHE_DIR/SEAGOAT_CONFIG_DIR; isolate test processes ([#1087](https://github.com/kantord/SeaGOAT/pull/1087))
- [**breaking**] support multiple projects in a single server instance ([#1080](https://github.com/kantord/SeaGOAT/pull/1080))

### Fixed

- *(deps)* update non-major dependencies ([#1148](https://github.com/kantord/SeaGOAT/pull/1148))
- release a removed project's resources and fail its waiting requests ([#1159](https://github.com/kantord/SeaGOAT/pull/1159))
- limit tokenizers to versions that work with chromadb ([#1158](https://github.com/kantord/SeaGOAT/pull/1158))
- disambiguate overlapping paths in generative results ([#1155](https://github.com/kantord/SeaGOAT/pull/1155))
- warn when remote search results are missing locally ([#1154](https://github.com/kantord/SeaGOAT/pull/1154))
- replace the default OpenAI model before it shuts down on January 14 ([#1152](https://github.com/kantord/SeaGOAT/pull/1152))
- *(deps)* stop using orjson, which has unpatched vulnerabilities ([#1157](https://github.com/kantord/SeaGOAT/pull/1157))
- *(deps)* update non-major dependencies ([#1146](https://github.com/kantord/SeaGOAT/pull/1146))
- *(deps)* update non-major dependencies ([#1142](https://github.com/kantord/SeaGOAT/pull/1142))
- *(deps)* update non-major dependencies ([#1138](https://github.com/kantord/SeaGOAT/pull/1138))
- *(deps)* update non-major dependencies ([#1135](https://github.com/kantord/SeaGOAT/pull/1135))
- clear idle pauses, reuse file lines and lock ONNX downloads ([#1130](https://github.com/kantord/SeaGOAT/pull/1130))
- rank files by match quality, not edit frequency ([#1129](https://github.com/kantord/SeaGOAT/pull/1129))
- stop reporting edits and slow servers as failures ([#1126](https://github.com/kantord/SeaGOAT/pull/1126))
- address review findings in indexing, queries and model download ([#1124](https://github.com/kantord/SeaGOAT/pull/1124))
- replan repository edits while an indexing backlog runs ([#1121](https://github.com/kantord/SeaGOAT/pull/1121))
- keep queries from waiting for indexing embeddings ([#1120](https://github.com/kantord/SeaGOAT/pull/1120))
- query against coherent, reference-counted snapshots ([#1118](https://github.com/kantord/SeaGOAT/pull/1118))
- sleep until maintenance and prune stale index rows ([#1117](https://github.com/kantord/SeaGOAT/pull/1117))
- *(deps)* update non-major dependencies ([#1115](https://github.com/kantord/SeaGOAT/pull/1115))
- complete indexing batches and recover failed work ([#1112](https://github.com/kantord/SeaGOAT/pull/1112))
- harden indexing maintenance, cache writes, and task ordering ([#1111](https://github.com/kantord/SeaGOAT/pull/1111))
- keep the better-scoring line when two sources find the same line ([#1109](https://github.com/kantord/SeaGOAT/pull/1109))
- keep ripgrep search working with NUL bytes and rank all matches ([#1108](https://github.com/kantord/SeaGOAT/pull/1108))
- add CLI request timeouts and stricter security and test checks ([#1105](https://github.com/kantord/SeaGOAT/pull/1105))
- *(ripgrep)* match line text only and retry invalid regex as literal ([#1102](https://github.com/kantord/SeaGOAT/pull/1102))
- index edits made during indexing and ignore context line distances ([#1099](https://github.com/kantord/SeaGOAT/pull/1099))
- *(ripgrep)* sanitize query terms and restore the exact-match bonus ([#1098](https://github.com/kantord/SeaGOAT/pull/1098))
- rank files by frecency and keep the best-matching lines ([#1096](https://github.com/kantord/SeaGOAT/pull/1096))
- prefer the closer match when merging same-line results ([#1095](https://github.com/kantord/SeaGOAT/pull/1095))
- avoid ZeroDivisionError on commits dated ahead of local time ([#1094](https://github.com/kantord/SeaGOAT/pull/1094))
- keep indexing while the server receives frequent requests ([#1091](https://github.com/kantord/SeaGOAT/pull/1091))

### Other

- *(deps)* lock file maintenance ([#1144](https://github.com/kantord/SeaGOAT/pull/1144))
- *(deps)* update dependency maturin to v1.17.3 ([#1153](https://github.com/kantord/SeaGOAT/pull/1153))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.8 ([#1149](https://github.com/kantord/SeaGOAT/pull/1149))
- cover OpenAI-compatible streaming over HTTP ([#1156](https://github.com/kantord/SeaGOAT/pull/1156))
- cover spinner update and thinking-block exclusion ([#1147](https://github.com/kantord/SeaGOAT/pull/1147))
- *(deps)* update dependency filelock to v4.3.0 [security] ([#1145](https://github.com/kantord/SeaGOAT/pull/1145))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.6 ([#1140](https://github.com/kantord/SeaGOAT/pull/1140))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.5 ([#1139](https://github.com/kantord/SeaGOAT/pull/1139))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.4 ([#1136](https://github.com/kantord/SeaGOAT/pull/1136))
- *(deps)* update dependency opentelemetry-api to v1.45.2 [security] ([#1137](https://github.com/kantord/SeaGOAT/pull/1137))
- query an indexed repo in the no-results test ([#1134](https://github.com/kantord/SeaGOAT/pull/1134))
- remove dead code and count a removed project's running batch ([#1132](https://github.com/kantord/SeaGOAT/pull/1132))
- wait for indexing before the server query snapshot ([#1128](https://github.com/kantord/SeaGOAT/pull/1128))
- give the non-UTF-8 filename test its own git identity ([#1125](https://github.com/kantord/SeaGOAT/pull/1125))
- switch to prek, fix the oauthlib CVE and the worker's msb version ([#1122](https://github.com/kantord/SeaGOAT/pull/1122))
- *(deps)* update dependency maturin to v1.16.0 ([#1116](https://github.com/kantord/SeaGOAT/pull/1116))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.3 ([#1114](https://github.com/kantord/SeaGOAT/pull/1114))
- run tests in random order with pytest-randomly ([#1107](https://github.com/kantord/SeaGOAT/pull/1107))
- add the missing embedding to the test embedding cache ([#1106](https://github.com/kantord/SeaGOAT/pull/1106))
- *(cli)* add a property test for picking blocks under the -l limit ([#1103](https://github.com/kantord/SeaGOAT/pull/1103))
- *(deps)* lock file maintenance ([#1100](https://github.com/kantord/SeaGOAT/pull/1100))
- cover cli_display and task_queue, check ranking under float noise ([#1092](https://github.com/kantord/SeaGOAT/pull/1092))
- pin test repo commit ages and start servers one way ([#1088](https://github.com/kantord/SeaGOAT/pull/1088))
- load the default embedding model once instead of per batch ([#1086](https://github.com/kantord/SeaGOAT/pull/1086))
- cache embeddings in a committed file and reuse one test repo ([#1085](https://github.com/kantord/SeaGOAT/pull/1085))
- a big batch of improvements ion testing practices ([#1083](https://github.com/kantord/SeaGOAT/pull/1083))
- *(deps)* update non-major dependencies ([#1079](https://github.com/kantord/SeaGOAT/pull/1079))
- *(deps)* update pre-commit hook astral-sh/ruff-pre-commit to v0.17.2 ([#1078](https://github.com/kantord/SeaGOAT/pull/1078))

## [1.6.1](https://github.com/kantord/SeaGOAT/compare/v1.6.0...v1.6.1) - 2026-10-25

### Fixed

- require patched certifi and uv, and harden workflows ([#1075](https://github.com/kantord/SeaGOAT/pull/1075))

## [1.6.0](https://github.com/kantord/SeaGOAT/compare/v1.5.0...v1.6.0) - 2026-10-24

### Added

- support Python 3.14 ([#1048](https://github.com/kantord/SeaGOAT/pull/1048))

### Fixed

- *(deps)* update chardet to v7 and mcp to v2, keep stop-words 2018 ([#1074](https://github.com/kantord/SeaGOAT/pull/1074))
- *(deps)* update dependency openai to v3 ([#1070](https://github.com/kantord/SeaGOAT/pull/1070))
- *(deps)* update dependency deepmerge to v3 ([#1068](https://github.com/kantord/SeaGOAT/pull/1068))
- *(deps)* update non-major dependencies ([#1053](https://github.com/kantord/SeaGOAT/pull/1053))

### Other

- *(deps)* update dependency syrupy to v6 ([#1065](https://github.com/kantord/SeaGOAT/pull/1065))
- *(deps)* update dependency pytest-cov to v7 ([#1064](https://github.com/kantord/SeaGOAT/pull/1064))
- *(deps)* update actions/setup-python action to v7 ([#1062](https://github.com/kantord/SeaGOAT/pull/1062))
- *(deps)* update pre-commit hook pre-commit/pre-commit-hooks to v6 ([#1066](https://github.com/kantord/SeaGOAT/pull/1066))
- *(deps)* update astral-sh/setup-uv action to v10.3.1 ([#1060](https://github.com/kantord/SeaGOAT/pull/1060))
- *(deps)* update actions/checkout action to v7 ([#1061](https://github.com/kantord/SeaGOAT/pull/1061))
- *(deps)* update codecov/codecov-action action to v7 ([#1063](https://github.com/kantord/SeaGOAT/pull/1063))
- *(deps)* lock file maintenance ([#1072](https://github.com/kantord/SeaGOAT/pull/1072))
- adopt ruff 0.17 and its default rules ([#1059](https://github.com/kantord/SeaGOAT/pull/1059))
- *(deps)* update pre-commit hook robertcraigie/pyright-python to v1.1.414 ([#1058](https://github.com/kantord/SeaGOAT/pull/1058))
- *(deps)* update dependency release-plz to v0.3.174 ([#1056](https://github.com/kantord/SeaGOAT/pull/1056))
- pin a stable Codecov action and stop coverage uploads failing tests ([#1055](https://github.com/kantord/SeaGOAT/pull/1055))
- drop unmaintained and unused dependencies ([#1054](https://github.com/kantord/SeaGOAT/pull/1054))
- *(deps)* lock file maintenance ([#1051](https://github.com/kantord/SeaGOAT/pull/1051))
- *(renovate)* fix maturin lookup and pyright grouping ([#1049](https://github.com/kantord/SeaGOAT/pull/1049))

## [1.5.0](https://github.com/kantord/SeaGOAT/compare/v0.54.17...v1.5.0) - 2026-10-24

The first release published to PyPI since 0.54.17, and the first one made with
release-plz.

### Security

- Repository `.seagoat.yml` files can no longer choose the embedding function
  (`server.chroma.embeddingFunction`). A malicious repository could use it to
  send any environment variable to a server of its choice when the repository
  was indexed. It is now only read from the global configuration file.
- The server now listens on `127.0.0.1` by default instead of all network
  interfaces. To host it for other computers, set `server.host` in the global
  configuration file.
- Repository `.seagoat.yml` files can no longer set `client.host`, which
  decides where the CLI sends queries. Set it in the global configuration file.
- When listening on localhost, the server rejects requests for other host
  names, so web pages cannot reach it through DNS rebinding.
- Queries starting with `-` are searched for instead of being passed to
  ripgrep as options.

### Fixed

- Searching no longer crashes the server when files have uncommitted changes
  that make them longer than the committed version.
- A failing request no longer stops the server from answering all later
  requests.
- Files whose names contain `:` or start with `-`, and files that are not
  valid in their detected encoding, can be searched.
- Text search builds its cache much faster.
- The CLI only reports an available update when PyPI has a newer version.

### Changed

- Part of indexing is now written in Rust, so the package ships as
  platform-specific wheels.
- Text search results come from the committed version of files, like semantic
  search results already did.
- Python 3.10 is no longer supported.

### Released in 1.0.0–1.4.1, which were tagged but never published to PyPI

- An MCP server (`seagoat-mcp`) for using SeaGOAT from AI agents.
- Configurable LLM providers for `--generative`.
- More configuration options, and batched ingestion into ChromaDB.
- Fixes for crashes on empty ripgrep caches and on files that are in the git
  history but not in `HEAD`.

## v0.54.18 (2025-05-22)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.10
  ([#916](https://github.com/kantord/SeaGOAT/pull/916),
  [`fc560b3`](https://github.com/kantord/SeaGOAT/commit/fc560b30b5c499afd95daa7c19e64850d75db16b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update codecov/codecov-action digest to 18283e0
  ([#911](https://github.com/kantord/SeaGOAT/pull/911),
  [`1ea9623`](https://github.com/kantord/SeaGOAT/commit/1ea9623a3b45fa94e0e055468bc878a355a16d95))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.37.3
  ([#909](https://github.com/kantord/SeaGOAT/pull/909),
  [`b942d4e`](https://github.com/kantord/SeaGOAT/commit/b942d4e284220e11c7bb2f8ecf7e5073a32c199b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.37.4
  ([#912](https://github.com/kantord/SeaGOAT/pull/912),
  [`b617a31`](https://github.com/kantord/SeaGOAT/commit/b617a3132169408588620dd7e021838662bf197e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.14
  ([#907](https://github.com/kantord/SeaGOAT/pull/907),
  [`5dc9e4c`](https://github.com/kantord/SeaGOAT/commit/5dc9e4cf191a29345e15835b7415fe1340ab676c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.401
  ([#915](https://github.com/kantord/SeaGOAT/pull/915),
  [`7f58f1b`](https://github.com/kantord/SeaGOAT/commit/7f58f1b85a5fdef58d8bdfaf4128ae5f09c4d0c6))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.10 ([#910](https://github.com/kantord/SeaGOAT/pull/910),
  [`2d78423`](https://github.com/kantord/SeaGOAT/commit/2d78423566ac3a495c25bc45290451dfd3885e9c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.17 (2025-05-14)

### Bug Fixes

- **deps**: Update dependency flask to v3.1.1 [security]
  ([#908](https://github.com/kantord/SeaGOAT/pull/908),
  [`326bd9a`](https://github.com/kantord/SeaGOAT/commit/326bd9ae09d8f276eae4322e3443a1086c4eec63))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency locust to v2.37.2
  ([#906](https://github.com/kantord/SeaGOAT/pull/906),
  [`1dab986`](https://github.com/kantord/SeaGOAT/commit/1dab986943da3e8221ba5a8f846d05980fddcf1f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.16 (2025-05-13)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.9
  ([#905](https://github.com/kantord/SeaGOAT/pull/905),
  [`53d1668`](https://github.com/kantord/SeaGOAT/commit/53d16680212dcb8b3cf594dcdf9a3f65b9d98ec9))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency exceptiongroup to v1.3.0
  ([#903](https://github.com/kantord/SeaGOAT/pull/903),
  [`9643308`](https://github.com/kantord/SeaGOAT/commit/96433086c1faf0f0a2d8781be7c81b3de8265eb2))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.37.1
  ([#896](https://github.com/kantord/SeaGOAT/pull/896),
  [`308fe21`](https://github.com/kantord/SeaGOAT/commit/308fe212ca15a420a3787d840a9fa2880a30f221))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.13
  ([#902](https://github.com/kantord/SeaGOAT/pull/902),
  [`d22ba8d`](https://github.com/kantord/SeaGOAT/commit/d22ba8d42752c191df60b7a578b2880ccf135951))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-timeout to v2.4.0
  ([#900](https://github.com/kantord/SeaGOAT/pull/900),
  [`ae922e4`](https://github.com/kantord/SeaGOAT/commit/ae922e480d6b84a45c5c2c87f401fde215a0e320))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.9 ([#901](https://github.com/kantord/SeaGOAT/pull/901),
  [`210f312`](https://github.com/kantord/SeaGOAT/commit/210f31217137684af9c8ccef211cbaae4fe0962a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.15 (2025-05-09)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.8
  ([#895](https://github.com/kantord/SeaGOAT/pull/895),
  [`4357a4f`](https://github.com/kantord/SeaGOAT/commit/4357a4fb65c5948c9f9b332c97cb44a1a8f20db6))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency jupyterlab-widgets to v3.0.15
  ([#898](https://github.com/kantord/SeaGOAT/pull/898),
  [`6c28395`](https://github.com/kantord/SeaGOAT/commit/6c283959a7349c381763cdca118d5555e7396dfd))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency matplotlib to v3.10.3
  ([#899](https://github.com/kantord/SeaGOAT/pull/899),
  [`6d4ff89`](https://github.com/kantord/SeaGOAT/commit/6d4ff8984020fe745d522adc6415a2969bf99626))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.21.1
  ([#893](https://github.com/kantord/SeaGOAT/pull/893),
  [`ce02c97`](https://github.com/kantord/SeaGOAT/commit/ce02c9730c7d4a77f70984360d0add2b4d2aecf7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.8 ([#892](https://github.com/kantord/SeaGOAT/pull/892),
  [`f08b116`](https://github.com/kantord/SeaGOAT/commit/f08b116b687e6a360eddc6ef13a22ab8351012d2))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.21.1
  ([#894](https://github.com/kantord/SeaGOAT/pull/894),
  [`a5ce8db`](https://github.com/kantord/SeaGOAT/commit/a5ce8dba2da603a46a81f1cf2e477ba0e79e4094))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update stacklok/frizbee-action action to v0.0.5
  ([#897](https://github.com/kantord/SeaGOAT/pull/897),
  [`ddad5c7`](https://github.com/kantord/SeaGOAT/commit/ddad5c70194cd51be68e7eb86ec56c10aed0aa0e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.14 (2025-04-30)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.18
  ([#891](https://github.com/kantord/SeaGOAT/pull/891),
  [`79e4be6`](https://github.com/kantord/SeaGOAT/commit/79e4be6ab84914eb065e8199ab07e3c69ae8ca8b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.13 (2025-04-29)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.17
  ([#890](https://github.com/kantord/SeaGOAT/pull/890),
  [`a6a8d38`](https://github.com/kantord/SeaGOAT/commit/a6a8d38b64b2d8bbef4f9eb206c79dfec669bd94))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.12 (2025-04-26)

### Bug Fixes

- **deps**: Update dependency blessed to v1.21.0
  ([#888](https://github.com/kantord/SeaGOAT/pull/888),
  [`c75d087`](https://github.com/kantord/SeaGOAT/commit/c75d0878555dc392206c01671781cfa8d6b3a9bb))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency ipython to v8.36.0
  ([#887](https://github.com/kantord/SeaGOAT/pull/887),
  [`be48d37`](https://github.com/kantord/SeaGOAT/commit/be48d37bf13685998bdc454acb997e9b22cbaf75))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.36.2
  ([#886](https://github.com/kantord/SeaGOAT/pull/886),
  [`2f30b1d`](https://github.com/kantord/SeaGOAT/commit/2f30b1d6b81ee259e00729480fa50c3cda9f7a74))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.11 (2025-04-25)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.7
  ([#885](https://github.com/kantord/SeaGOAT/pull/885),
  [`970a33a`](https://github.com/kantord/SeaGOAT/commit/970a33ac83197ee038503cbce18e6d49ee948916))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update actions/setup-python digest to a26af69
  ([#881](https://github.com/kantord/SeaGOAT/pull/881),
  [`3a30ac7`](https://github.com/kantord/SeaGOAT/commit/3a30ac7c841447d56caab50c5e8edbd5d02cff25))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.36.1
  ([#884](https://github.com/kantord/SeaGOAT/pull/884),
  [`e236e3a`](https://github.com/kantord/SeaGOAT/commit/e236e3af531ae45810f800c977ee92b81e750955))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.400
  ([#882](https://github.com/kantord/SeaGOAT/pull/882),
  [`31d9b4f`](https://github.com/kantord/SeaGOAT/commit/31d9b4f11e41905c6bd2ff9ff185efed22edf593))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.7 ([#883](https://github.com/kantord/SeaGOAT/pull/883),
  [`480a903`](https://github.com/kantord/SeaGOAT/commit/480a9033202407efca1e7355b2b88a0f87ec355a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update stacklok/frizbee-action action to v0.0.3
  ([#880](https://github.com/kantord/SeaGOAT/pull/880),
  [`2d3bbbb`](https://github.com/kantord/SeaGOAT/commit/2d3bbbb9945d653f8171284b5c76e80c3ec26579))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.10 (2025-04-22)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.6
  ([#879](https://github.com/kantord/SeaGOAT/pull/879),
  [`8296487`](https://github.com/kantord/SeaGOAT/commit/82964871866f46016ee4c509c5eeee404c6b380d))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency mkdocs-material to v9.6.12
  ([#876](https://github.com/kantord/SeaGOAT/pull/876),
  [`830cb8c`](https://github.com/kantord/SeaGOAT/commit/830cb8cd495a45ec5c32cb5f49923b31934c0a6d))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.6 ([#877](https://github.com/kantord/SeaGOAT/pull/877),
  [`ce0efcd`](https://github.com/kantord/SeaGOAT/commit/ce0efcdfb42a37dd22d930927899c017be53ff71))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.9 (2025-04-17)

### Bug Fixes

- **deps**: Update dependency ollama to v0.4.8 ([#875](https://github.com/kantord/SeaGOAT/pull/875),
  [`7f50d68`](https://github.com/kantord/SeaGOAT/commit/7f50d682c04b6f106bd494692a3d680edf340fcd))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.8 (2025-04-16)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.5
  ([#874](https://github.com/kantord/SeaGOAT/pull/874),
  [`cff01b0`](https://github.com/kantord/SeaGOAT/commit/cff01b038295d30afc64d0ef29e0a8a7de3239d9))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update codecov/codecov-action digest to ad3126e
  ([#872](https://github.com/kantord/SeaGOAT/pull/872),
  [`9ca4fc9`](https://github.com/kantord/SeaGOAT/commit/9ca4fc9f5ece457e76c8b204354da90398fd44d7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency jupyterlab-widgets to v3.0.14
  ([#870](https://github.com/kantord/SeaGOAT/pull/870),
  [`be4393e`](https://github.com/kantord/SeaGOAT/commit/be4393ef43c4e70bfd62428087e5dd91db3dd988))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.35.0
  ([#873](https://github.com/kantord/SeaGOAT/pull/873),
  [`7a39c3a`](https://github.com/kantord/SeaGOAT/commit/7a39c3adc3ce7215261df2defa75aea51cff6226))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.399
  ([#869](https://github.com/kantord/SeaGOAT/pull/869),
  [`692d842`](https://github.com/kantord/SeaGOAT/commit/692d8424d6b3029152656818c36dea9c2b59a11a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.5 ([#871](https://github.com/kantord/SeaGOAT/pull/871),
  [`a7385de`](https://github.com/kantord/SeaGOAT/commit/a7385de2492d03de1737f6b886024c5abf8db302))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.7 (2025-04-10)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.4
  ([#868](https://github.com/kantord/SeaGOAT/pull/868),
  [`94bb559`](https://github.com/kantord/SeaGOAT/commit/94bb559b763f414d4930043d7f4b87ba61f427c0))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency locust to v2.34.1
  ([#867](https://github.com/kantord/SeaGOAT/pull/867),
  [`2f66b73`](https://github.com/kantord/SeaGOAT/commit/2f66b738a521bc786c4c189e575c052358b80455))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.6 (2025-04-08)

### Bug Fixes

- **deps**: Update dependency chromadb to v1.0.3
  ([#866](https://github.com/kantord/SeaGOAT/pull/866),
  [`49fc531`](https://github.com/kantord/SeaGOAT/commit/49fc531359f898b715bc72fcc17848d558bebd37))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency ipython to v8.35.0
  ([#865](https://github.com/kantord/SeaGOAT/pull/865),
  [`ba184ba`](https://github.com/kantord/SeaGOAT/commit/ba184baeabdc3ea52750c61b2cdde7f9deae08be))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.34.0
  ([#864](https://github.com/kantord/SeaGOAT/pull/864),
  [`82274b3`](https://github.com/kantord/SeaGOAT/commit/82274b32c997d8fa9e70038d1184b270404d4a42))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-cov to v6.1.1
  ([#863](https://github.com/kantord/SeaGOAT/pull/863),
  [`cb1432d`](https://github.com/kantord/SeaGOAT/commit/cb1432d7e5d654bfa2eeaa4064b679fdf269c517))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.4 ([#862](https://github.com/kantord/SeaGOAT/pull/862),
  [`140d78e`](https://github.com/kantord/SeaGOAT/commit/140d78e96e4d4130d0c90f8d0761f1705c8107da))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.5 (2025-04-04)

### Bug Fixes

- **deps**: Update dependency chromadb to v1 ([#861](https://github.com/kantord/SeaGOAT/pull/861),
  [`d63f5e3`](https://github.com/kantord/SeaGOAT/commit/d63f5e3482b0f17353bac2716fdcb5f536e109e7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update actions/setup-python digest to 8d9ed9a
  ([#854](https://github.com/kantord/SeaGOAT/pull/854),
  [`edc796a`](https://github.com/kantord/SeaGOAT/commit/edc796a7ef9ead6eff27055d8cd0baadf931e0e3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.10
  ([#857](https://github.com/kantord/SeaGOAT/pull/857),
  [`8946925`](https://github.com/kantord/SeaGOAT/commit/894692507c26a5eb189310b0935f4b853a8973a1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.11
  ([#858](https://github.com/kantord/SeaGOAT/pull/858),
  [`37e3f8f`](https://github.com/kantord/SeaGOAT/commit/37e3f8f1dc5e94f6fbc0dc422a5cadf66eb560a8))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.398
  ([#856](https://github.com/kantord/SeaGOAT/pull/856),
  [`301a675`](https://github.com/kantord/SeaGOAT/commit/301a67500b5af4cb81a78e6655db6cb72ba992f3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-asyncio to ^0.26.0
  ([#855](https://github.com/kantord/SeaGOAT/pull/855),
  [`ef6d5eb`](https://github.com/kantord/SeaGOAT/commit/ef6d5eb8541a93b8926b473cbbc8c63ef177b23a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-cov to v6.1.0
  ([#859](https://github.com/kantord/SeaGOAT/pull/859),
  [`02bee6b`](https://github.com/kantord/SeaGOAT/commit/02bee6b36c122852afbdcc9b60d616f3ca8e42ac))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.3 ([#860](https://github.com/kantord/SeaGOAT/pull/860),
  [`3f0b699`](https://github.com/kantord/SeaGOAT/commit/3f0b699505aab2af5306b37ea1c40f4e9a887698))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.4 (2025-03-25)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.16
  ([#853](https://github.com/kantord/SeaGOAT/pull/853),
  [`d1ccd90`](https://github.com/kantord/SeaGOAT/commit/d1ccd900ee44e87e725685a541e0ae1113bd149a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency ipython to v8.34.0
  ([#837](https://github.com/kantord/SeaGOAT/pull/837),
  [`b5c21f6`](https://github.com/kantord/SeaGOAT/commit/b5c21f6d4b7961730c5d0790df0b1fea0197badc))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.33.1
  ([#839](https://github.com/kantord/SeaGOAT/pull/839),
  [`e7b627c`](https://github.com/kantord/SeaGOAT/commit/e7b627c3d96a92301e990f98b0da28811edc0102))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.33.2
  ([#844](https://github.com/kantord/SeaGOAT/pull/844),
  [`962556f`](https://github.com/kantord/SeaGOAT/commit/962556f54272f472082c77da6a438f28d251118b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.8
  ([#841](https://github.com/kantord/SeaGOAT/pull/841),
  [`c433930`](https://github.com/kantord/SeaGOAT/commit/c4339304f5db43cf9764442bfd49abe3680483b5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.9
  ([#845](https://github.com/kantord/SeaGOAT/pull/845),
  [`3f12397`](https://github.com/kantord/SeaGOAT/commit/3f12397985ddc2709fc92ab859103c37277e01c1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pre-commit to v4.2.0
  ([#846](https://github.com/kantord/SeaGOAT/pull/846),
  [`792dfa9`](https://github.com/kantord/SeaGOAT/commit/792dfa9658f0af26c6ddd417f0ecb8f2c4ea3bda))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.397
  ([#847](https://github.com/kantord/SeaGOAT/pull/847),
  [`5a33822`](https://github.com/kantord/SeaGOAT/commit/5a33822981b22f2de8516aae0f2c33d97bbcdf26))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to ^0.10.0 ([#842](https://github.com/kantord/SeaGOAT/pull/842),
  [`fd60cbc`](https://github.com/kantord/SeaGOAT/commit/fd60cbc8c15533a9dab2da39805bfaa0b1e22d5b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to ^0.11.0 ([#843](https://github.com/kantord/SeaGOAT/pull/843),
  [`b126c38`](https://github.com/kantord/SeaGOAT/commit/b126c38f74d2fe21c7980472b24872143cdb8692))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.1 ([#849](https://github.com/kantord/SeaGOAT/pull/849),
  [`ff3399a`](https://github.com/kantord/SeaGOAT/commit/ff3399a6101f32eb1d031c65b2c28db5531341bd))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.11.2 ([#850](https://github.com/kantord/SeaGOAT/pull/850),
  [`e334988`](https://github.com/kantord/SeaGOAT/commit/e3349880d72476a739b43c36c5627bbfba64d2ea))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.10 ([#836](https://github.com/kantord/SeaGOAT/pull/836),
  [`2092008`](https://github.com/kantord/SeaGOAT/commit/209200853fb6a6d39ef50d05be2f71eb6bbf9864))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency syrupy to v4.9.0 ([#838](https://github.com/kantord/SeaGOAT/pull/838),
  [`38f8fad`](https://github.com/kantord/SeaGOAT/commit/38f8fad55907f500151147d444e899ea37db46b1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency syrupy to v4.9.1 ([#851](https://github.com/kantord/SeaGOAT/pull/851),
  [`2641cc5`](https://github.com/kantord/SeaGOAT/commit/2641cc5d8eb28890d65b39b77875562566ec870f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.3 (2025-03-03)

### Bug Fixes

- Stop spinner before printing error
  ([`a775043`](https://github.com/kantord/SeaGOAT/commit/a77504339b943be4267dd9a2f63f457c952c3d64))

### Chores

- **deps**: Update dependency mkdocs-material to v9.6.7
  ([#834](https://github.com/kantord/SeaGOAT/pull/834),
  [`2d74e39`](https://github.com/kantord/SeaGOAT/commit/2d74e3951321083b11f907eb0f22e12ff75594f5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.2 (2025-03-02)

### Bug Fixes

- Skip empty lines in vimgrep output
  ([`177955d`](https://github.com/kantord/SeaGOAT/commit/177955d38f44751e5373f8662c82071326f2f257))


## v0.54.1 (2025-03-02)

### Bug Fixes

- Show all error messages on stderr
  ([`0e47cab`](https://github.com/kantord/SeaGOAT/commit/0e47cabe4c6ecd5d46830333ec4baf50e37d8643))

- Show halo on stderr
  ([`7d4435a`](https://github.com/kantord/SeaGOAT/commit/7d4435ad002e01966059ac2245b04a6eb95062ab))

### Chores

- **deps**: Update codecov/codecov-action digest to 0565863
  ([#822](https://github.com/kantord/SeaGOAT/pull/822),
  [`2a08a5f`](https://github.com/kantord/SeaGOAT/commit/2a08a5fa517184207295074c0cf84b7aee1165a6))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ipython to v8.33.0
  ([#827](https://github.com/kantord/SeaGOAT/pull/827),
  [`ab69043`](https://github.com/kantord/SeaGOAT/commit/ab69043db0d60fd9b00d820dcb59071d82c0bbbe))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.32.10
  ([#812](https://github.com/kantord/SeaGOAT/pull/812),
  [`5ab6429`](https://github.com/kantord/SeaGOAT/commit/5ab6429d58dbc0e9b0d9e8ec3a79c81de51dce65))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.33.0
  ([#820](https://github.com/kantord/SeaGOAT/pull/820),
  [`567ba2a`](https://github.com/kantord/SeaGOAT/commit/567ba2a20a7e22b0fb09c0133af9f1b439ffadcb))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency matplotlib to v3.10.1
  ([#825](https://github.com/kantord/SeaGOAT/pull/825),
  [`9904f8b`](https://github.com/kantord/SeaGOAT/commit/9904f8bccdc007e1fdd66325db9723282f4dfff3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.5
  ([#813](https://github.com/kantord/SeaGOAT/pull/813),
  [`6c3f630`](https://github.com/kantord/SeaGOAT/commit/6c3f6302e6325e0b27752d936295d5474669cf55))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.6
  ([#829](https://github.com/kantord/SeaGOAT/pull/829),
  [`a00917e`](https://github.com/kantord/SeaGOAT/commit/a00917e14fafd28130970f985c15e490a4c7aa29))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.395
  ([#823](https://github.com/kantord/SeaGOAT/pull/823),
  [`dbabc02`](https://github.com/kantord/SeaGOAT/commit/dbabc02c4e96c146fd4ef02c23b0bf4e9c85d326))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.396
  ([`9beb75d`](https://github.com/kantord/SeaGOAT/commit/9beb75de603a2515ec945132b94dd849761542e7))

- **deps**: Update dependency pytest to v8.3.5
  ([`d685c2f`](https://github.com/kantord/SeaGOAT/commit/d685c2f985a4bd0f0f3a8781ff88d3ca3471e88b))

- **deps**: Update dependency python-semantic-release to v9.20.0
  ([#810](https://github.com/kantord/SeaGOAT/pull/810),
  [`7700e1d`](https://github.com/kantord/SeaGOAT/commit/7700e1d4054346dae237ccc08074a0aa951cf7e5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.21.0
  ([#817](https://github.com/kantord/SeaGOAT/pull/817),
  [`924d9cc`](https://github.com/kantord/SeaGOAT/commit/924d9cc827d3649f9a59eff0a4026b7cf3abe0a1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.7 ([#815](https://github.com/kantord/SeaGOAT/pull/815),
  [`78ff12e`](https://github.com/kantord/SeaGOAT/commit/78ff12e95de2f57e9e1d145fd29f6a6a9719677a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.8 ([#824](https://github.com/kantord/SeaGOAT/pull/824),
  [`8368927`](https://github.com/kantord/SeaGOAT/commit/8368927eb329776fedeeae9b3e619677fb5a5385))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.9 ([#826](https://github.com/kantord/SeaGOAT/pull/826),
  [`8d06eef`](https://github.com/kantord/SeaGOAT/commit/8d06eefc1b74f5a123541c438a46ca7da216b54e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency syrupy to v4.8.2 ([#816](https://github.com/kantord/SeaGOAT/pull/816),
  [`1b9b33c`](https://github.com/kantord/SeaGOAT/commit/1b9b33c3cdd878b34950f7ce889b9f6f7907cb4e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to 31b23f5
  ([#814](https://github.com/kantord/SeaGOAT/pull/814),
  [`d859358`](https://github.com/kantord/SeaGOAT/commit/d85935857804ef02a7c7e3e71853bcf4d32eb30c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to db8f07d
  ([#819](https://github.com/kantord/SeaGOAT/pull/819),
  [`e9e4b07`](https://github.com/kantord/SeaGOAT/commit/e9e4b07cd9fb874f7f73fcd84d2c19eadf75ba22))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.20.0
  ([#811](https://github.com/kantord/SeaGOAT/pull/811),
  [`6d02083`](https://github.com/kantord/SeaGOAT/commit/6d02083ae76eb2ec990c8b967d56d9981de6b95e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.21.0
  ([#818](https://github.com/kantord/SeaGOAT/pull/818),
  [`66c18fa`](https://github.com/kantord/SeaGOAT/commit/66c18fa44a7261fd50e7526df697c22118ffbecf))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.54.0 (2025-02-16)

### Chores

- Update dependencies
  ([`e55ef6a`](https://github.com/kantord/SeaGOAT/commit/e55ef6af9b6803fdb1292ca62ad7195b2e9dc970))

### Features

- Add loading spinner
  ([`7d62aa7`](https://github.com/kantord/SeaGOAT/commit/7d62aa7345229601675077cf918b9232aaa8c2a9))

- Stream response from ollama
  ([`4506a85`](https://github.com/kantord/SeaGOAT/commit/4506a85a03d1ec8ca7d975ac3a058c04f7dff757))

### Refactoring

- Extract enhance_results()
  ([`78472f2`](https://github.com/kantord/SeaGOAT/commit/78472f23521c8875bbb553ba5f182ddbfa2f2273))

- Extract enhance_results()
  ([`0facb1b`](https://github.com/kantord/SeaGOAT/commit/0facb1b394e2b70ebc1c91fa55a9f95be4cfff40))

- Extract get_prompt()
  ([`1091a1d`](https://github.com/kantord/SeaGOAT/commit/1091a1d8155ccc4544c38127e7b142d198562adc))


## v0.53.1 (2025-02-16)

### Bug Fixes

- **deps**: Update dependency deepmerge to v2
  ([`5ac4059`](https://github.com/kantord/SeaGOAT/commit/5ac4059236032346c2206941901cf513aad3954c))

### Chores

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v4.1.1
  ([`932e649`](https://github.com/kantord/SeaGOAT/commit/932e6498dd7f4ad85dbf652f3cae600421e8d669))


## v0.53.0 (2025-02-16)

### Features

- Use existing formatting options for --generative
  ([`02abe94`](https://github.com/kantord/SeaGOAT/commit/02abe946d534fb2c1af6ed38ce99ec370a1a02ce))


## v0.52.0 (2025-02-16)

### Features

- Add experimental --generative option
  ([`a4d0c75`](https://github.com/kantord/SeaGOAT/commit/a4d0c755463f9f6cefa9a331fa14451b504ec99e))


## v0.51.3 (2025-02-15)

### Bug Fixes

- **deps**: Update dependency deepmerge to v2 ([#802](https://github.com/kantord/SeaGOAT/pull/802),
  [`68b545b`](https://github.com/kantord/SeaGOAT/commit/68b545b65243dc295a3300bf3a0a8b0234ecbb86))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.51.2 (2025-02-14)

### Bug Fixes

- **deps**: Update dependency psutil to v7 ([#800](https://github.com/kantord/SeaGOAT/pull/800),
  [`33ab1ff`](https://github.com/kantord/SeaGOAT/commit/33ab1ff2d43a279aa71e66ae2c542e0124f89c6e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency locust to v2.32.9
  ([#777](https://github.com/kantord/SeaGOAT/pull/777),
  [`893f4ad`](https://github.com/kantord/SeaGOAT/commit/893f4ad1a01f9ffa4b71832ee03ea2c00c7c4d56))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.3
  ([#778](https://github.com/kantord/SeaGOAT/pull/778),
  [`c64daf6`](https://github.com/kantord/SeaGOAT/commit/c64daf6ed21423428ef9e6ab4f39de0117d2f1b2))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.6.4
  ([#798](https://github.com/kantord/SeaGOAT/pull/798),
  [`a4e1525`](https://github.com/kantord/SeaGOAT/commit/a4e1525a76b7f089810d8bc5f9b643fe61aa0342))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.394
  ([#799](https://github.com/kantord/SeaGOAT/pull/799),
  [`2ff53cf`](https://github.com/kantord/SeaGOAT/commit/2ff53cff9cc8b4c70dfb6892951aa14d014e42de))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.18.0
  ([#790](https://github.com/kantord/SeaGOAT/pull/790),
  [`55690be`](https://github.com/kantord/SeaGOAT/commit/55690bea48b9068bc1e7473f0a545893b329edce))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.18.1
  ([#792](https://github.com/kantord/SeaGOAT/pull/792),
  [`054cfe1`](https://github.com/kantord/SeaGOAT/commit/054cfe149c4dfe0f34c620e87722a5b45d3da373))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.19.1
  ([#795](https://github.com/kantord/SeaGOAT/pull/795),
  [`fef3d27`](https://github.com/kantord/SeaGOAT/commit/fef3d27b23c62bd229844f550be761f48bf12203))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.5 ([#791](https://github.com/kantord/SeaGOAT/pull/791),
  [`b803a6f`](https://github.com/kantord/SeaGOAT/commit/b803a6f3a5bc27960d0a96db3788f313d2fd643d))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.9.6 ([#794](https://github.com/kantord/SeaGOAT/pull/794),
  [`fc750c9`](https://github.com/kantord/SeaGOAT/commit/fc750c9e4df70d15c32853927f716c547eacf419))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v4
  ([#797](https://github.com/kantord/SeaGOAT/pull/797),
  [`6f4ff70`](https://github.com/kantord/SeaGOAT/commit/6f4ff70e0d8dc4e1f39190a0a268dbb3bebe9edb))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to 20d40f6
  ([#788](https://github.com/kantord/SeaGOAT/pull/788),
  [`8843234`](https://github.com/kantord/SeaGOAT/commit/88432342b62616923da574d17932163881a769c2))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.18.0
  ([#786](https://github.com/kantord/SeaGOAT/pull/786),
  [`8f15f38`](https://github.com/kantord/SeaGOAT/commit/8f15f38fd37b7a78735d744a3d8a21df32a10d12))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.18.1
  ([#793](https://github.com/kantord/SeaGOAT/pull/793),
  [`a4c930d`](https://github.com/kantord/SeaGOAT/commit/a4c930d274c9dffbe43403140f9bd941652b175a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.19.1
  ([#796](https://github.com/kantord/SeaGOAT/pull/796),
  [`d82dae0`](https://github.com/kantord/SeaGOAT/commit/d82dae009d1e4c687a9d60f6a3ea18d5cf6ad616))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release digest to d33da26
  ([#789](https://github.com/kantord/SeaGOAT/pull/789),
  [`d98a212`](https://github.com/kantord/SeaGOAT/commit/d98a212a75cfbf755248db8ba1079eb83bba8999))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.51.1 (2025-02-05)

### Bug Fixes

- **deps**: Update dependency chromadb to ^0.6.0
  ([`68ac885`](https://github.com/kantord/SeaGOAT/commit/68ac885e732b3a24b03b9989cf01d97d585497b4))

### Chores

- **deps**: Update actions/setup-python digest to 4237552
  ([#781](https://github.com/kantord/SeaGOAT/pull/781),
  [`127a1a6`](https://github.com/kantord/SeaGOAT/commit/127a1a65d20ad6f8d317568c8e41e6bcc90f5e6e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update codecov/codecov-action digest to 13ce06b
  ([#782](https://github.com/kantord/SeaGOAT/pull/782),
  [`5971e18`](https://github.com/kantord/SeaGOAT/commit/5971e1881567683a280391a4d2363aa9b13c2ab4))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-asyncio to ^0.25.0
  ([#784](https://github.com/kantord/SeaGOAT/pull/784),
  [`41a0ec9`](https://github.com/kantord/SeaGOAT/commit/41a0ec9a3eb3e430bc838affd953f9a6561c8c5e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to ^0.9.0 ([#785](https://github.com/kantord/SeaGOAT/pull/785),
  [`b1fb303`](https://github.com/kantord/SeaGOAT/commit/b1fb303acb9ef6954a831bbc9421909097101cfe))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to e1dad8a
  ([#783](https://github.com/kantord/SeaGOAT/pull/783),
  [`1503652`](https://github.com/kantord/SeaGOAT/commit/1503652ddcf154aa566e73c6be2deaafbb47cc8f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python docker tag to v3.13
  ([`825bc5f`](https://github.com/kantord/SeaGOAT/commit/825bc5f4e029424922343147c42528a1d9938fac))


## v0.51.0 (2025-02-04)

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.46
  ([#772](https://github.com/kantord/SeaGOAT/pull/772),
  [`5882888`](https://github.com/kantord/SeaGOAT/commit/58828884f5f6f3d34a0d2fbf4128ff9f3f9382c5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.8.1 ([#773](https://github.com/kantord/SeaGOAT/pull/773),
  [`f973eb9`](https://github.com/kantord/SeaGOAT/commit/f973eb9459e6649783e2fd67a246e44592a625c0))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency syrupy to v4.8.0 ([#769](https://github.com/kantord/SeaGOAT/pull/769),
  [`4101ba2`](https://github.com/kantord/SeaGOAT/commit/4101ba23d497a1b5bff6f8454e77c5ded21af46b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to 218af42
  ([#770](https://github.com/kantord/SeaGOAT/pull/770),
  [`f2a9564`](https://github.com/kantord/SeaGOAT/commit/f2a95649dd4573558c38f173879654de56bf1774))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Documentation

- Add note about codegate
  ([`c9320c7`](https://github.com/kantord/SeaGOAT/commit/c9320c79573fbc52b4326554f8eb693242463a4b))

- Avoid lint failure because of CodeGate note
  ([`f919d29`](https://github.com/kantord/SeaGOAT/commit/f919d291f93442c7be44989904404dbf19db49da))

### Features

- Support python 3.13
  ([`51949e4`](https://github.com/kantord/SeaGOAT/commit/51949e4193e89f394d42b947a26ab9629bd4fb3b))


## v0.50.1 (2024-11-24)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.12
  ([#768](https://github.com/kantord/SeaGOAT/pull/768),
  [`c29d1b4`](https://github.com/kantord/SeaGOAT/commit/c29d1b44a7d824502d78c9205d48c69508a154aa))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.50.0 (2024-11-23)

### Chores

- **deps**: Update codecov/codecov-action digest to 015f24e
  ([#765](https://github.com/kantord/SeaGOAT/pull/765),
  [`fb350cc`](https://github.com/kantord/SeaGOAT/commit/fb350ccd20447167e193b8e0c0e32f25bdd33360))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update codecov/codecov-action digest to 05f5a9c
  ([#762](https://github.com/kantord/SeaGOAT/pull/762),
  [`cbc55d7`](https://github.com/kantord/SeaGOAT/commit/cbc55d76dbaa33c2a5a9a2d2a83ad912d5f67fa7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update codecov/codecov-action digest to 985343d
  ([#763](https://github.com/kantord/SeaGOAT/pull/763),
  [`5efea72`](https://github.com/kantord/SeaGOAT/commit/5efea72436739e0f09c2fef9ad31ecd2b22e3713))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.5.45
  ([#764](https://github.com/kantord/SeaGOAT/pull/764),
  [`c23f07f`](https://github.com/kantord/SeaGOAT/commit/c23f07f23579d7e39cffa1437533f03bff16f23f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to ^0.8.0 ([#767](https://github.com/kantord/SeaGOAT/pull/767),
  [`275bafd`](https://github.com/kantord/SeaGOAT/commit/275bafddbfda1c70c59e1952dc9c7e2f9396db83))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Features

- Add an option to limit maximum commits used for frecency
  ([#756](https://github.com/kantord/SeaGOAT/pull/756),
  [`44bd95e`](https://github.com/kantord/SeaGOAT/commit/44bd95e3af48d0e6cff590275d6a2a798ae60557))

* feat: Add an option to limit maximum commits used for frecency

Refs #711

* chore: Add debug logging

* chore: Add tests/refactor


## v0.49.7 (2024-11-19)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.20
  ([#761](https://github.com/kantord/SeaGOAT/pull/761),
  [`869dec8`](https://github.com/kantord/SeaGOAT/commit/869dec8c6984161c93adee21123cd420faa0ff3f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update codecov/codecov-action action to v5
  ([#759](https://github.com/kantord/SeaGOAT/pull/759),
  [`1a795b4`](https://github.com/kantord/SeaGOAT/commit/1a795b4b2a8e7632a748f3df7939ade028571202))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.49.6 (2024-11-18)

### Bug Fixes

- **deps**: Update dependency deepmerge to v2 ([#741](https://github.com/kantord/SeaGOAT/pull/741),
  [`fc80527`](https://github.com/kantord/SeaGOAT/commit/fc8052798f18b68ba209b8266c4d6008de42601e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency flask to v3.1.0 ([#758](https://github.com/kantord/SeaGOAT/pull/758),
  [`5d7e3e2`](https://github.com/kantord/SeaGOAT/commit/5d7e3e29ba51c0d30b33b2d08b1ac697410be052))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency orjson to v3.10.11
  ([#754](https://github.com/kantord/SeaGOAT/pull/754),
  [`58031e4`](https://github.com/kantord/SeaGOAT/commit/58031e463d85305b9bd2bb0b53a742c4fd2c026c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency pytest-cov to v6 ([#748](https://github.com/kantord/SeaGOAT/pull/748),
  [`3f78387`](https://github.com/kantord/SeaGOAT/commit/3f78387c03fd2a0e96618346e8faaf07091cdbea))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v9.14.0
  ([#757](https://github.com/kantord/SeaGOAT/pull/757),
  [`58a3351`](https://github.com/kantord/SeaGOAT/commit/58a33510656c705f0d70ea38714957077b960307))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.49.5 (2024-11-18)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.18
  ([#743](https://github.com/kantord/SeaGOAT/pull/743),
  [`ca01afa`](https://github.com/kantord/SeaGOAT/commit/ca01afa58a30f0fa420a771000a1e9827191f683))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency setuptools to v75.5.0
  ([#746](https://github.com/kantord/SeaGOAT/pull/746),
  [`67527b9`](https://github.com/kantord/SeaGOAT/commit/67527b9ab89de01e8a68c8b1777428eb9ca677a3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency tqdm to v4.67.0 ([#742](https://github.com/kantord/SeaGOAT/pull/742),
  [`075fd42`](https://github.com/kantord/SeaGOAT/commit/075fd42d607cf4f866c22c15e49fbee38ef8af61))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency locust to v2.32.3
  ([#745](https://github.com/kantord/SeaGOAT/pull/745),
  [`9fce5aa`](https://github.com/kantord/SeaGOAT/commit/9fce5aa56076c0559aa5f74525207df4725d2826))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.5.44
  ([#752](https://github.com/kantord/SeaGOAT/pull/752),
  [`587938a`](https://github.com/kantord/SeaGOAT/commit/587938a9fa622466f1cc3aef1b978a0e499ccff5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.389
  ([#750](https://github.com/kantord/SeaGOAT/pull/750),
  [`366e68b`](https://github.com/kantord/SeaGOAT/commit/366e68bf190e2f7e3b149498ac4aaf29acb18cfe))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency python-semantic-release to v9.14.0
  ([#755](https://github.com/kantord/SeaGOAT/pull/755),
  [`b79a122`](https://github.com/kantord/SeaGOAT/commit/b79a12294f27d03a0bfdb702e4b0619a84f8dab1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.7.4 ([#753](https://github.com/kantord/SeaGOAT/pull/753),
  [`314eb4b`](https://github.com/kantord/SeaGOAT/commit/314eb4bad5188289420e1236a638132bb45b15c7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update pypa/gh-action-pypi-publish digest to 93e8795
  ([#749](https://github.com/kantord/SeaGOAT/pull/749),
  [`f2de1d3`](https://github.com/kantord/SeaGOAT/commit/f2de1d3b67d05bd6c057f9b98b0001a915de8c94))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.49.4 (2024-11-18)

### Bug Fixes

- Fix ignore logic
  ([`9d302ae`](https://github.com/kantord/SeaGOAT/commit/9d302ae5832f57cd9ae02904a5fa3d067ca05541))

* fix: Fix processing files from .gitignore

Refs #711

* refactor: Move filtering ignored files to Repository class

* ruff format

* chore: Add a test

* chore: Cleanup

* chore: Smallest possible working sleep time

* refactor: Add separate add_file_delete_commit function

* refactor: Use rg instead of git ls-files

* chore: Fix test name

- **deps**: Update dependency waitress to v3.0.1 [security]
  ([#747](https://github.com/kantord/SeaGOAT/pull/747),
  [`9382b6b`](https://github.com/kantord/SeaGOAT/commit/9382b6b025ff5ca70e2692a108e039640439f29e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- Update lockfile
  ([`5b0079e`](https://github.com/kantord/SeaGOAT/commit/5b0079e986aa8b3527f9f063dc3fc294b71da76f))

### Documentation

- Fixes in docs
  ([`b2f661d`](https://github.com/kantord/SeaGOAT/commit/b2f661d6b5183acccba9459114f8459fce00e614))


## v0.49.3 (2024-10-26)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.10
  ([`bfbfd97`](https://github.com/kantord/SeaGOAT/commit/bfbfd9719fe75b581d2aea9965cc4702a9c50fee))

### Chores

- **deps**: Update actions/checkout digest to 11bd719
  ([`c23effa`](https://github.com/kantord/SeaGOAT/commit/c23effaa4d75613e894ef3f96329caad6eece38e))

- **deps**: Update actions/setup-python digest to 0b93645
  ([`3b670ee`](https://github.com/kantord/SeaGOAT/commit/3b670ee8dbc8f2be03e500f99d9353ca15717f84))

- **deps**: Update dependency ipython to v8.29.0
  ([`a9c35f4`](https://github.com/kantord/SeaGOAT/commit/a9c35f4494d5c13c296a6173728ea7259a68a5ce))

- **deps**: Update dependency mkdocs-material to v9.5.42
  ([`551f27f`](https://github.com/kantord/SeaGOAT/commit/551f27f9447339b8e79be270b6dc57959ec9ad3f))

- **deps**: Update dependency psutil to v6.1.0
  ([`c6d648f`](https://github.com/kantord/SeaGOAT/commit/c6d648ff5308def87c09d197a78aaedb6b32e028))

- **deps**: Update dependency pyright to v1.1.386
  ([`8011530`](https://github.com/kantord/SeaGOAT/commit/8011530c11a51db827e4003a1eaf5e0fc44df204))

- **deps**: Update dependency python-semantic-release to v9.12.0
  ([`4459d20`](https://github.com/kantord/SeaGOAT/commit/4459d201c5132ef90b4a30a76f393b34ba71bd42))

- **deps**: Update dependency ruff to ^0.7.0
  ([`8dcdf32`](https://github.com/kantord/SeaGOAT/commit/8dcdf32e1e306cd9bc38b70eaa34e64d16a40e13))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.12.0
  ([`eec5c84`](https://github.com/kantord/SeaGOAT/commit/eec5c844a966d6b9a164c7df0972cbb3968187de))


## v0.49.2 (2024-10-16)

### Bug Fixes

- **deps**: Update dependency setuptools to v75
  ([`01948cf`](https://github.com/kantord/SeaGOAT/commit/01948cf9d266e3fabaa02a1b30bfbee54f9463fc))

- **deps**: Update dependency tqdm to v4.66.5
  ([`af52f6e`](https://github.com/kantord/SeaGOAT/commit/af52f6e8e3c3eb865ecdf8f9243718f171450265))

### Chores

- **deps**: Update dependency locust to v2.32.0
  ([`ef52fe6`](https://github.com/kantord/SeaGOAT/commit/ef52fe6b224e80e0396081cab14f32209e3e655e))

- **deps**: Update dependency mkdocs-material to v9.5.41
  ([`9744ef7`](https://github.com/kantord/SeaGOAT/commit/9744ef7c663615de4a2de3aa8cafa5bf62718e6d))

- **deps**: Update dependency python-semantic-release to v9.11.1
  ([`1c824e1`](https://github.com/kantord/SeaGOAT/commit/1c824e1f3a0a8901edbd1684eab938936c62a34d))


## v0.49.1 (2024-10-16)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.15
  ([`ed586be`](https://github.com/kantord/SeaGOAT/commit/ed586be0bcbe6bfa8c314fc8fbab736531178959))

### Chores

- **deps**: Update dependency pyright to v1.1.385
  ([`b24078c`](https://github.com/kantord/SeaGOAT/commit/b24078c6bbde7d74b26b0cae05ac4046ba264a40))


## v0.49.0 (2024-10-16)

### Chores

- **deps**: Update dependency python-semantic-release to v9.11.0
  ([`f64f6c4`](https://github.com/kantord/SeaGOAT/commit/f64f6c43b3aad62f22deb6750a6f2d6b4b214b8c))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.11.0
  ([`54f4bf6`](https://github.com/kantord/SeaGOAT/commit/54f4bf62079e3b3438ee914e473c19ea0b2c756b))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.11.1
  ([`455e30e`](https://github.com/kantord/SeaGOAT/commit/455e30ecbaa4290804b73ec14fab94eaeff70d40))

### Features

- Add --reverse option
  ([`3f37df4`](https://github.com/kantord/SeaGOAT/commit/3f37df4837f33158b37e1b178f048ac840004578))

Refs #610


## v0.48.19 (2024-10-11)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.13
  ([`9204c4c`](https://github.com/kantord/SeaGOAT/commit/9204c4cf59380598e545164612f4e7c8cb23f160))

### Chores

- **deps**: Update dependency ipython to v8.28.0
  ([`d012ad5`](https://github.com/kantord/SeaGOAT/commit/d012ad5b27b7b9213b536965cbe7f080c3688654))

- **deps**: Update dependency mkdocs-material to v9.5.40
  ([`c815b27`](https://github.com/kantord/SeaGOAT/commit/c815b2778dc16ccf2d6326394d07a8a8ca1fe71a))

- **deps**: Update dependency pre-commit to v4
  ([`daec041`](https://github.com/kantord/SeaGOAT/commit/daec041f59d4c449e84a8a13dcdaa21d02bc1488))

- **deps**: Update dependency python-semantic-release to v9.10.1
  ([`e687e17`](https://github.com/kantord/SeaGOAT/commit/e687e17ed83d018875748d62daa160df5d4178d3))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.10.1
  ([`14b47d9`](https://github.com/kantord/SeaGOAT/commit/14b47d9c784818c086a867a25232ff90c9c01945))


## v0.48.18 (2024-10-09)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.12
  ([`0d3a3a5`](https://github.com/kantord/SeaGOAT/commit/0d3a3a52670750ed257b289f92129267835cd6a2))

### Chores

- **deps**: Update actions/checkout digest to eef6144
  ([`dfd0355`](https://github.com/kantord/SeaGOAT/commit/dfd035520fcde6060456330effccad34b1ea6884))

- **deps**: Update actions/setup-python digest to f677139
  ([`426078e`](https://github.com/kantord/SeaGOAT/commit/426078e3c78a53dc5b8465f7cd42fa43e2b9c9a5))

- **deps**: Update codecov/codecov-action digest to b9fd7d1
  ([`3eaf924`](https://github.com/kantord/SeaGOAT/commit/3eaf924d2e233422e6e6059aa0f08fa92a243e86))

- **deps**: Update dependency jupyterlab-widgets to v3.0.13
  ([`f4bd6a6`](https://github.com/kantord/SeaGOAT/commit/f4bd6a6d97dbd2137e81433454247b876a87e9a1))

- **deps**: Update dependency locust to v2.31.3
  ([`247dc08`](https://github.com/kantord/SeaGOAT/commit/247dc0809dc1db8d2131bba3197504aa1d8a3f36))

- **deps**: Update dependency locust to v2.31.8
  ([`217fa23`](https://github.com/kantord/SeaGOAT/commit/217fa230b910faa4a69b34434dec2596c9dc4e3b))

- **deps**: Update dependency mkdocs-material to v9.5.32
  ([`af1f398`](https://github.com/kantord/SeaGOAT/commit/af1f398ded626ee92071a3ff316ab85855b5a4d9))

- **deps**: Update dependency mkdocs-material to v9.5.33
  ([`7fb4a99`](https://github.com/kantord/SeaGOAT/commit/7fb4a99f63558fd48bacecbb1857143c2cf88cb9))

- **deps**: Update dependency mkdocs-material to v9.5.39
  ([`2078af3`](https://github.com/kantord/SeaGOAT/commit/2078af3104b4c65d473abaa339d0f326e26f9afb))

- **deps**: Update dependency pandas to v2.2.3
  ([`a5be513`](https://github.com/kantord/SeaGOAT/commit/a5be51368895da8c31d8919fea7a65c11ac49380))

- **deps**: Update dependency pyright to v1.1.376
  ([`a71cd53`](https://github.com/kantord/SeaGOAT/commit/a71cd533b347a651618c15fbff3b7550b299b4b2))

- **deps**: Update dependency pyright to v1.1.377
  ([`e106466`](https://github.com/kantord/SeaGOAT/commit/e1064668c846111ac242ddb5600460841ee70d4e))

- **deps**: Update dependency pyright to v1.1.383
  ([`dd4e20a`](https://github.com/kantord/SeaGOAT/commit/dd4e20afa98c70f9daad66ed16a1cfa612b32769))

- **deps**: Update dependency pyright to v1.1.384
  ([`10d3a30`](https://github.com/kantord/SeaGOAT/commit/10d3a30d3a473b50448c647dd6ba97c914228cbf))

- **deps**: Update dependency pytest to v8.3.3
  ([`7bf0ad4`](https://github.com/kantord/SeaGOAT/commit/7bf0ad4e5ce1919e10cd9735aa3be8f0513c78c6))

- **deps**: Update dependency pytest-asyncio to ^0.24.0
  ([`e8a52ec`](https://github.com/kantord/SeaGOAT/commit/e8a52ecb58d609e6c8c9b15486091801e979fd80))

- **deps**: Update dependency python-semantic-release to v9.10.0
  ([`62996db`](https://github.com/kantord/SeaGOAT/commit/62996dbf05fcc6bb4a47f09c8f9a36554821cda5))

- **deps**: Update dependency python-semantic-release to v9.8.7
  ([`bea018f`](https://github.com/kantord/SeaGOAT/commit/bea018fd4a70449803ac9b5c34f697ea3940cb59))

- **deps**: Update dependency ruff to ^0.6.0
  ([`0875511`](https://github.com/kantord/SeaGOAT/commit/087551169b03d34b01a00dac258d5a3cb9a5ad0a))

- **deps**: Update dependency ruff to v0.6.1
  ([`f1c7611`](https://github.com/kantord/SeaGOAT/commit/f1c7611d568c14d79d95fecbd90595a1c1ae29a0))

- **deps**: Update dependency ruff to v0.6.2
  ([`f731dda`](https://github.com/kantord/SeaGOAT/commit/f731ddae4a830a059fe2c72704e9932284e30d62))

- **deps**: Update dependency ruff to v0.6.9
  ([`a86ec77`](https://github.com/kantord/SeaGOAT/commit/a86ec77271e1f7ebc097577d35c5ac68874eb35a))

- **deps**: Update dependency syrupy to v4.6.3
  ([`eaaf7c7`](https://github.com/kantord/SeaGOAT/commit/eaaf7c7541f35102bd3add6ea02fae041425cadb))

- **deps**: Update dependency syrupy to v4.7.1
  ([`f5db24b`](https://github.com/kantord/SeaGOAT/commit/f5db24ba4a0e459c483a34c1fd4806c10c4d6adc))

- **deps**: Update dependency syrupy to v4.7.2
  ([`891da64`](https://github.com/kantord/SeaGOAT/commit/891da643454dc73498484f3259bd74e962bb1cf0))

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v3
  ([`64f56b8`](https://github.com/kantord/SeaGOAT/commit/64f56b8a45cb6e2a32f716431e86462e5461ea83))

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v3.0.1
  ([`cbaa908`](https://github.com/kantord/SeaGOAT/commit/cbaa9088ce97bb9831465a9882eb098e43404929))

- **deps**: Update pypa/gh-action-pypi-publish digest to 0ab0b79
  ([`9f7cf3b`](https://github.com/kantord/SeaGOAT/commit/9f7cf3b4a00f1c27c06e4be8e169e58e2c9a66d1))

- **deps**: Update pypa/gh-action-pypi-publish digest to 3697819
  ([`060f1a9`](https://github.com/kantord/SeaGOAT/commit/060f1a9f91409747fb7569e49c67fc33a461dba3))

- **deps**: Update pypa/gh-action-pypi-publish digest to 8a08d61
  ([`71a17da`](https://github.com/kantord/SeaGOAT/commit/71a17da6b6c9b65b0a9d58a96676f9555ca762ad))

- **deps**: Update pypa/gh-action-pypi-publish digest to f760068
  ([`7e2ba52`](https://github.com/kantord/SeaGOAT/commit/7e2ba52faddcfd7c52b4c1eb5ad560e64b71cd04))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.7
  ([`90b57ec`](https://github.com/kantord/SeaGOAT/commit/90b57ec00b4d395490245ec1bc32cdf8698a2ff4))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.8
  ([`ad0eac6`](https://github.com/kantord/SeaGOAT/commit/ad0eac653a944d34121f7e6b7df4946b094a634e))


## v0.48.17 (2024-08-13)

### Bug Fixes

- **deps**: Update dependency setuptools to v72.2.0
  ([`7a43db3`](https://github.com/kantord/SeaGOAT/commit/7a43db324e668a216bd9a2f313cc6d1cc49c36eb))

### Chores

- **deps**: Update dependency matplotlib to v3.9.2
  ([`b059260`](https://github.com/kantord/SeaGOAT/commit/b059260c1e7b4c2aab557cfb9c6d00fda35295d8))


## v0.48.16 (2024-08-09)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.7
  ([`9da1afb`](https://github.com/kantord/SeaGOAT/commit/9da1afb94e379c1bb1bfe990cb020cca7eaa759d))

### Chores

- **deps**: Update dependency pyright to v1.1.375
  ([`9581fe3`](https://github.com/kantord/SeaGOAT/commit/9581fe31493b80e86a5ce8197e982aae7a9b8076))

- **deps**: Update dependency ruff to v0.5.7
  ([`d8a2a4d`](https://github.com/kantord/SeaGOAT/commit/d8a2a4d8af02db1f305fc338fde9bd91fe4ba34a))


## v0.48.15 (2024-08-07)

### Bug Fixes

- **deps**: Update dependency pyyaml to v6.0.2
  ([`e1e8d7a`](https://github.com/kantord/SeaGOAT/commit/e1e8d7ab2de5d2f15073df470867476c6047db8c))

### Chores

- **deps**: Update dependency locust to v2.30.0
  ([`3b0820d`](https://github.com/kantord/SeaGOAT/commit/3b0820ddc00cbcfb81b40ecaf586028cd4fd900b))

- **deps**: Update dependency locust to v2.31.1
  ([`cdee6cc`](https://github.com/kantord/SeaGOAT/commit/cdee6cc4120d60331e223938bae510a976081f3e))

- **deps**: Update dependency locust to v2.31.2
  ([`55f4a9b`](https://github.com/kantord/SeaGOAT/commit/55f4a9b7dc2cfbda22a7799dbc3f6b2b75fa02cd))

- **deps**: Update dependency mkdocs-material to v9.5.31
  ([`2d5993e`](https://github.com/kantord/SeaGOAT/commit/2d5993ea4b34ecc8eacc1e637f3f0f2cbcc862f5))

- **deps**: Update dependency pyright to v1.1.374
  ([`9083f4c`](https://github.com/kantord/SeaGOAT/commit/9083f4c6e0b9b103a24ac6b5c45adce304982fdd))

- **deps**: Update dependency ruff to v0.5.6
  ([`9e00f28`](https://github.com/kantord/SeaGOAT/commit/9e00f2828373283b89632d7973287d914cb5e42f))

- **deps**: Update snok/install-poetry digest to 76e04a9
  ([`64ab0c2`](https://github.com/kantord/SeaGOAT/commit/64ab0c239b63d86adc3ebe24c7e5acd50fa73336))

- **deps**: Update snok/install-poetry digest to 972a0e7
  ([`f4458a2`](https://github.com/kantord/SeaGOAT/commit/f4458a2186c7af91ec3d0ccf1b96fe395ce82878))


## v0.48.14 (2024-07-29)

### Bug Fixes

- **deps**: Update dependency setuptools to v72.1.0
  ([`80213c4`](https://github.com/kantord/SeaGOAT/commit/80213c4cd930ac4622c61a4fa94e0bdc5a3685d1))


## v0.48.13 (2024-07-29)

### Bug Fixes

- **deps**: Update dependency setuptools to v72
  ([`a64ba50`](https://github.com/kantord/SeaGOAT/commit/a64ba5013de6ef9e62c256a1c8c5113473dc4e32))

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.30
  ([`9647ea6`](https://github.com/kantord/SeaGOAT/commit/9647ea600657e02ed8c21376688350b59ab337f2))

- **deps**: Update dependency pre-commit to v3.8.0
  ([`8bbb558`](https://github.com/kantord/SeaGOAT/commit/8bbb558f169cbbee29ed86f4be249acf96e0cd7b))

- **deps**: Update dependency pyright to v1.1.373
  ([`568181d`](https://github.com/kantord/SeaGOAT/commit/568181dfe10eb13f82565a8f1fc613db1b0f39fb))

- **deps**: Update dependency pytest to v8.3.2
  ([`eb30212`](https://github.com/kantord/SeaGOAT/commit/eb3021202cf76682edf7d8067a83558e10916fe7))

- **deps**: Update dependency ruff to v0.5.5
  ([`1a6d2b9`](https://github.com/kantord/SeaGOAT/commit/1a6d2b9f50d8e6a3ca47d039769c2f516b158e8c))


## v0.48.12 (2024-07-23)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.5.5
  ([`a933f79`](https://github.com/kantord/SeaGOAT/commit/a933f796af2aee7cc0e9b2a1dbf7721825523792))


## v0.48.11 (2024-07-21)

### Bug Fixes

- **deps**: Update dependency setuptools to v71.1.0
  ([`761284d`](https://github.com/kantord/SeaGOAT/commit/761284d7d912a56d5f4821a55234c3dc91b977f2))

### Chores

- **deps**: Update dependency pytest to v8.3.1
  ([`b793896`](https://github.com/kantord/SeaGOAT/commit/b7938967b86e8821bfffdf6aad11745a93c78ab0))

- **deps**: Update dependency python-semantic-release to v9.8.6
  ([`ce98bdc`](https://github.com/kantord/SeaGOAT/commit/ce98bdc15676f6986c73135516cd0732cff6aa77))

- **deps**: Update dependency ruff to v0.5.4
  ([`3e0e32c`](https://github.com/kantord/SeaGOAT/commit/3e0e32cc9f2ce571d59fb35c41638f5854f187d4))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.6
  ([`e2d060c`](https://github.com/kantord/SeaGOAT/commit/e2d060ca210de8a11d0f748af6cd9eb385ce066f))


## v0.48.10 (2024-07-20)

### Bug Fixes

- **deps**: Update dependency setuptools to v71.0.4
  ([`bf8f894`](https://github.com/kantord/SeaGOAT/commit/bf8f8942acf1ec81a561491fcd9032932a9eb431))


## v0.48.9 (2024-07-19)

### Bug Fixes

- **deps**: Update dependency setuptools to v71.0.3
  ([`ec62444`](https://github.com/kantord/SeaGOAT/commit/ec624441465cdf425b2ffa0e7a04e448328bc561))

### Chores

- **deps**: Update dependency ruff to v0.5.3
  ([`6601c63`](https://github.com/kantord/SeaGOAT/commit/6601c63a6aaca44eacc0973f79c0b433864951b7))


## v0.48.8 (2024-07-18)

### Bug Fixes

- **deps**: Update dependency setuptools to v71.0.1
  ([`da1b546`](https://github.com/kantord/SeaGOAT/commit/da1b546eb8f192e5f48881327b774184b7404cd8))


## v0.48.7 (2024-07-18)

### Bug Fixes

- **deps**: Update dependency setuptools to v71
  ([`f27eb66`](https://github.com/kantord/SeaGOAT/commit/f27eb66309ba792ded8f9cae35d85b5abe20414e))

### Chores

- **deps**: Update dependency pyright to v1.1.372
  ([`d847712`](https://github.com/kantord/SeaGOAT/commit/d8477124f2f11a6fff8eac1f7bd0e7464f6d1ee3))

- **deps**: Update dependency pytest-asyncio to v0.23.8
  ([`2b99fa3`](https://github.com/kantord/SeaGOAT/commit/2b99fa384ce94189b0140012bb8855499eba35db))


## v0.48.6 (2024-07-15)

### Bug Fixes

- **deps**: Update dependency setuptools to v70.3.0
  ([`984b414`](https://github.com/kantord/SeaGOAT/commit/984b4142bb2fb355e4f563be6056c1b4cf1948d9))


## v0.48.5 (2024-07-15)

### Bug Fixes

- **deps**: Update dependency jsonschema to v4.23.0
  ([`ecc2517`](https://github.com/kantord/SeaGOAT/commit/ecc2517347c0102f59119ad52f8d276d447729f3))

### Chores

- Add .python-version
  ([`46c18fb`](https://github.com/kantord/SeaGOAT/commit/46c18fbf320f42fe078dd02986e072af2722eee6))

- **deps**: Update actions/setup-python digest to 39cd149
  ([`ebf07f5`](https://github.com/kantord/SeaGOAT/commit/ebf07f5e59b022b0dcc06ab962c43026b51f9cda))

- **deps**: Update dependency exceptiongroup to v1.2.2
  ([`3434f23`](https://github.com/kantord/SeaGOAT/commit/3434f23c75f24804303708768d8615490a385800))

- **deps**: Update dependency matplotlib to v3.9.1
  ([`8194e4a`](https://github.com/kantord/SeaGOAT/commit/8194e4a03d8a5bfc03b448eac5ca4d97625afc43))

- **deps**: Update dependency mkdocs-material to v9.5.29
  ([`b5c5167`](https://github.com/kantord/SeaGOAT/commit/b5c5167647e06cac6bc6042e773985546a121ed1))

- **deps**: Update dependency pyright to v1.1.370
  ([`06919fe`](https://github.com/kantord/SeaGOAT/commit/06919fed8ea47ffe49472ba9d40a4e7f6e125a4a))

- **deps**: Update dependency pyright to v1.1.371
  ([`d1b186d`](https://github.com/kantord/SeaGOAT/commit/d1b186de3533cec2dadb4348f7761f48b50678c1))

- **deps**: Update dependency python-semantic-release to v9.8.4
  ([`4c4442e`](https://github.com/kantord/SeaGOAT/commit/4c4442e0c8ac9825ffbb94f270254a3d91bb6414))

- **deps**: Update dependency python-semantic-release to v9.8.5
  ([`f053814`](https://github.com/kantord/SeaGOAT/commit/f0538143944245df15a57dc759c16d2e6cdc2561))

- **deps**: Update dependency ruff to v0.5.1
  ([`b11660b`](https://github.com/kantord/SeaGOAT/commit/b11660b2cbc535d4cb825220ff1bbbf27371b1fb))

- **deps**: Update dependency ruff to v0.5.2
  ([`59719c8`](https://github.com/kantord/SeaGOAT/commit/59719c8bf8b37f58dcb6188caea934d062accde9))

- **deps**: Update python docker tag to v3.12
  ([`d504a90`](https://github.com/kantord/SeaGOAT/commit/d504a902561c208a51eb8ca7d6ebe971d0dcee92))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.4
  ([`c48b9be`](https://github.com/kantord/SeaGOAT/commit/c48b9bef7fcac3043927a8f7de62487398da01f3))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.5
  ([`0025e48`](https://github.com/kantord/SeaGOAT/commit/0025e48b9924391cb1eab6eb69afe312deafe187))

### Documentation

- Update server.md
  ([`f6e7b9c`](https://github.com/kantord/SeaGOAT/commit/f6e7b9cda724adfaec26cdf2b5cff6c4c4d24a81))

withing -> within


## v0.48.4 (2024-07-02)

### Bug Fixes

- **deps**: Update dependency orjson to v3.10.6
  ([`1f6f6d2`](https://github.com/kantord/SeaGOAT/commit/1f6f6d25428d7df23bd90f24fa56f3b8db9c52cb))

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.28
  ([`ed64e59`](https://github.com/kantord/SeaGOAT/commit/ed64e59aa999f689557ab854f72152243b2db460))

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v2.7.2
  ([`038e0cf`](https://github.com/kantord/SeaGOAT/commit/038e0cff4d70a08739e68411731e4776fe59a706))


## v0.48.3 (2024-07-01)

### Bug Fixes

- **deps**: Update dependency setuptools to v70.2.0
  ([`093176e`](https://github.com/kantord/SeaGOAT/commit/093176e8e88cc7fa119deb7b8dcdd5cb5c2d3281))

### Chores

- Remove benchmark folder
  ([`4297ab6`](https://github.com/kantord/SeaGOAT/commit/4297ab694eb80b4c11554dc58a75c6f2d36579b4))

this benchmark approach didn't work well because it was not too accurate and people didn't
  understand how to run the benchmark anyways

- **deps**: Update dependency ipykernel to v6.29.5
  ([`cf5bcbb`](https://github.com/kantord/SeaGOAT/commit/cf5bcbb0be9a915ac3eed0b1e3b697a2f2df7090))


## v0.48.2 (2024-06-30)

### Bug Fixes

- Fix git --object-only usage
  ([`22f9fd5`](https://github.com/kantord/SeaGOAT/commit/22f9fd5ba60f16a911a1668ca16a9026617699cb))

I don't have such in my git 2.34.1, so I had to fix it in an obvious way

style: apply auto-formatting to the code


## v0.48.1 (2024-06-28)

### Bug Fixes

- **deps**: Update dependency setuptools to v70
  ([`a84c447`](https://github.com/kantord/SeaGOAT/commit/a84c447be5387b13834fd294d42eab3d588dadfa))

### Chores

- **deps**: Update dependency ipython to v8.26.0
  ([`deb0a18`](https://github.com/kantord/SeaGOAT/commit/deb0a18b933032c689a6ef575a0465debacc3e94))

- **deps**: Update dependency psutil to v6
  ([`612b5ea`](https://github.com/kantord/SeaGOAT/commit/612b5eaa5171346198a9c12e9dc6404883460f66))

- **deps**: Update dependency ruff to ^0.5.0
  ([`3117f04`](https://github.com/kantord/SeaGOAT/commit/3117f0444b5e6e08c52a51fb20f9ae26a5fb8798))

- **deps**: Update ksxgithub/github-actions-deploy-aur action to v2.7.1
  ([`86310b7`](https://github.com/kantord/SeaGOAT/commit/86310b7cbd664c1ec3bbe93d21c1d171e2e5bfe9))

- **deps**: Update pypa/gh-action-pypi-publish digest to fb9fc6a
  ([`e35de2b`](https://github.com/kantord/SeaGOAT/commit/e35de2be3e8d7607edebbfdc290d4dbbd6282306))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.8.3
  ([`29833e1`](https://github.com/kantord/SeaGOAT/commit/29833e15cbaaec911c1611506f0ea9f73078ea65))

- **deps**: Update stacklok/frizbee-action action to v0.0.2
  ([`9cf35c4`](https://github.com/kantord/SeaGOAT/commit/9cf35c46b646469e398c53648c0bc15434da804e))

### Code Style

- Apply autoformatting to frizbee.yml
  ([`3bde231`](https://github.com/kantord/SeaGOAT/commit/3bde231ec8bbc252de4ef0aeb3e6e428196e2b55))


## v0.48.0 (2024-06-27)

### Chores

- Update lockfile
  ([`2dcf05f`](https://github.com/kantord/SeaGOAT/commit/2dcf05f16132d31d9535706e8c1c5293df284c9d))

- **deps**: Update actions/checkout digest to 692973e
  ([`8061790`](https://github.com/kantord/SeaGOAT/commit/8061790957c5ef42042123298db5417fe0d47145))

- **deps**: Update codecov/codecov-action digest to e28ff12
  ([`7edbe36`](https://github.com/kantord/SeaGOAT/commit/7edbe36df53e724f7f053b19274bc4e6c1e2f53f))

- **deps**: Update dependency pyright to v1.1.354
  ([`dfdcaa1`](https://github.com/kantord/SeaGOAT/commit/dfdcaa16bca2c82b4705a343f0a452503c3c6422))

- **deps**: Update dependency pytest-cov to v5
  ([`0ebc5c9`](https://github.com/kantord/SeaGOAT/commit/0ebc5c9ebcef30aa7c93a325aaee53590f3eb16b))

- **deps**: Update dependency ruff to v0.3.3
  ([`dde86c6`](https://github.com/kantord/SeaGOAT/commit/dde86c63dd17830a84637c0cdc2bf9e67bba8d49))

### Features

- Use the latest version of chromadb
  ([`23d64e9`](https://github.com/kantord/SeaGOAT/commit/23d64e9e94d0c1ae246b8d09cfe4bd12f3ad386b))


## v0.47.20 (2024-03-13)

### Bug Fixes

- **deps**: Update dependency setuptools to v69.2.0
  ([`649c4d0`](https://github.com/kantord/SeaGOAT/commit/649c4d0de166a7320e88ffd92071a26f244f486c))

### Chores

- **deps**: Update dependency ipython to v8.22.2
  ([`2c01e9b`](https://github.com/kantord/SeaGOAT/commit/2c01e9b7e2850513b6f9f00ec4fd7d9b38469463))

- **deps**: Update dependency locust to v2.24.0
  ([`03b8ca2`](https://github.com/kantord/SeaGOAT/commit/03b8ca299394e72a72822fb0faf6a7e74dce476f))

- **deps**: Update dependency mkdocs-material to v9.5.12
  ([`7068b44`](https://github.com/kantord/SeaGOAT/commit/7068b44a74e697a1febbc2d8ad748357a0b61fb6))

- **deps**: Update dependency mkdocs-material to v9.5.13
  ([`decf7d5`](https://github.com/kantord/SeaGOAT/commit/decf7d5b3ce63585773b099554adc51550962954))

- **deps**: Update dependency pyright to v1.1.352
  ([`a817268`](https://github.com/kantord/SeaGOAT/commit/a81726807a20c255831b165c3c4726850d432064))

- **deps**: Update dependency pyright to v1.1.353
  ([`4d66d9c`](https://github.com/kantord/SeaGOAT/commit/4d66d9c7d2c6054ba470a8268ca28d735e80c499))

- **deps**: Update dependency pytest to v8.1.0
  ([`4047105`](https://github.com/kantord/SeaGOAT/commit/4047105616361391adacd0ef8bc70108bc8a18b5))

- **deps**: Update dependency pytest to v8.1.1
  ([`fa287c4`](https://github.com/kantord/SeaGOAT/commit/fa287c41cbc99c1d8221e36125e018d50f7928ef))

- **deps**: Update dependency pytest-timeout to v2.3.1
  ([`492534d`](https://github.com/kantord/SeaGOAT/commit/492534d9e4de89b15deb6b62d297c50fe7c4e49b))

- **deps**: Update dependency ruff to ^0.3.0
  ([`6e154b9`](https://github.com/kantord/SeaGOAT/commit/6e154b93e6ee7d2178edcf71b8f6d4f3da8253f3))

- **deps**: Update dependency ruff to v0.3.1
  ([`88cb5c7`](https://github.com/kantord/SeaGOAT/commit/88cb5c7176903a5aaeb686f3390762701913f4d8))

- **deps**: Update dependency ruff to v0.3.2
  ([`33ecdbc`](https://github.com/kantord/SeaGOAT/commit/33ecdbc0da2fab5d4d5d62db5c59dc57527b4f0e))


## v0.47.19 (2024-02-28)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.24
  ([`d1b988d`](https://github.com/kantord/SeaGOAT/commit/d1b988d2b2b6ef2c4674768a2e19326896ee7b11))

### Chores

- **deps**: Update dependency ipykernel to v6.29.3
  ([`c427e92`](https://github.com/kantord/SeaGOAT/commit/c427e92c3882c814b8d88d8c10bcd073c90c4f56))

- **deps**: Update dependency mkdocs-material to v9.5.11
  ([`f96b2b0`](https://github.com/kantord/SeaGOAT/commit/f96b2b0997c79c352217ec92a354eaf37bbf3ad2))

- **deps**: Update dependency pytest to v8
  ([`0853bfb`](https://github.com/kantord/SeaGOAT/commit/0853bfb7f50b42e50d506d5af994cdc71309a1a0))

- **deps**: Update dependency pytest-testmon to v2.1.1
  ([`84f86c6`](https://github.com/kantord/SeaGOAT/commit/84f86c60b4d330399b94a4f7b5b7091085504e3c))

- **deps**: Update dependency python-semantic-release to v9.1.1
  ([`9e2b8e5`](https://github.com/kantord/SeaGOAT/commit/9e2b8e564ee09b8db6f2676cf166bd0039ba94fb))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.1.1
  ([`60583e5`](https://github.com/kantord/SeaGOAT/commit/60583e5320961fcf61426dfd717df5275f149214))


## v0.47.18 (2024-02-24)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.15
  ([`b966a25`](https://github.com/kantord/SeaGOAT/commit/b966a25c09f49bae9a3f449a082505cfc17f7f73))

### Chores

- **deps**: Update dependency pandas to v2.2.1
  ([`767e337`](https://github.com/kantord/SeaGOAT/commit/767e33748ba09fc214d6b11d0e94feadec40db7f))


## v0.47.17 (2024-02-23)

### Bug Fixes

- **deps**: Update dependency setuptools to v69.1.1
  ([`5b87e15`](https://github.com/kantord/SeaGOAT/commit/5b87e15d93594edf9419e7fb5219e10bc9908d7c))


## v0.47.16 (2024-02-23)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.23
  ([`c24d4cb`](https://github.com/kantord/SeaGOAT/commit/c24d4cb8f613fee277fd980c4c310833d35c5762))

### Chores

- **deps**: Update dependency ipython to v8.22.1
  ([`f3c2330`](https://github.com/kantord/SeaGOAT/commit/f3c233096c71eb3ebece744d314b3c61ad55b65d))

- **deps**: Update dependency mkdocs-material to v9.5.10
  ([`945c169`](https://github.com/kantord/SeaGOAT/commit/945c1690b42b079eb75d5d50e8e5892379917a40))

- **deps**: Update dependency pre-commit to v3.6.2
  ([`8596ec0`](https://github.com/kantord/SeaGOAT/commit/8596ec0996b429a77340057399f364d806ba6be1))

- **deps**: Update dependency pyright to v1.1.351
  ([`87695b4`](https://github.com/kantord/SeaGOAT/commit/87695b4e2c7488d9045c4153903a1f6b40fa8289))

- **deps**: Update dependency ruff to v0.2.2
  ([`dc31603`](https://github.com/kantord/SeaGOAT/commit/dc31603bf33a2060527c7c5fd73a7f09811ba0f4))


## v0.47.15 (2024-02-16)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.42
  ([`f96aa27`](https://github.com/kantord/SeaGOAT/commit/f96aa2794fa02fb7601fce59d6a7e45f05a2a3fd))

### Chores

- **deps**: Update dependency matplotlib to v3.8.3
  ([`512ed64`](https://github.com/kantord/SeaGOAT/commit/512ed643fc4fb38edf2683300c86db65742128b4))

- **deps**: Update dependency python-semantic-release to v9.1.0
  ([`359ec45`](https://github.com/kantord/SeaGOAT/commit/359ec455a0064a23cbab89e8021c068697f30866))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.1.0
  ([`12911a9`](https://github.com/kantord/SeaGOAT/commit/12911a9827da43a74f0f2101ca3edf812b92f918))


## v0.47.14 (2024-02-14)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.14
  ([`f893bcf`](https://github.com/kantord/SeaGOAT/commit/f893bcf3e1a573f76584b2f356eab228f3bf39b1))


## v0.47.13 (2024-02-12)

### Bug Fixes

- **deps**: Update dependency setuptools to v69.1.0
  ([`98059d4`](https://github.com/kantord/SeaGOAT/commit/98059d44c55c8563b4810a192461287778e1d6b4))

### Chores

- **deps**: Update dependency locust to v2.23.1
  ([`31aa3d1`](https://github.com/kantord/SeaGOAT/commit/31aa3d174f0dc713f99c02d7c2d6f7cc36e55dbc))


## v0.47.12 (2024-02-11)

### Bug Fixes

- **deps**: Update dependency tqdm to v4.66.2
  ([`320147e`](https://github.com/kantord/SeaGOAT/commit/320147e8b08b84c30ffd50007dd03c304f0ae485))

### Chores

- **deps**: Update dependency ipykernel to v6.29.1
  ([`7d9e251`](https://github.com/kantord/SeaGOAT/commit/7d9e251bc60eb352246e93c4c5bb87b6666a421e))

- **deps**: Update dependency ipykernel to v6.29.2
  ([`ee34694`](https://github.com/kantord/SeaGOAT/commit/ee34694ff833b5a13002561498ec14b6c1c4d288))

- **deps**: Update dependency jupyterlab-widgets to v3.0.10
  ([`c0909bf`](https://github.com/kantord/SeaGOAT/commit/c0909bfa46872408b681d98c81a2a22acda97495))

- **deps**: Update dependency mkdocs-material to v9.5.8
  ([`9dc898b`](https://github.com/kantord/SeaGOAT/commit/9dc898bfd68432677b5ba88d0300a43b7125b5f4))

- **deps**: Update dependency mkdocs-material to v9.5.9
  ([`adac751`](https://github.com/kantord/SeaGOAT/commit/adac75130f505dafff790b0b889910fd6cba29c2))

- **deps**: Update dependency pre-commit to v3.6.1
  ([`96e40f8`](https://github.com/kantord/SeaGOAT/commit/96e40f8a0ed1be43cd0eb8fb787039274c33fd7f))

- **deps**: Update dependency pyright to v1.1.350
  ([`010e859`](https://github.com/kantord/SeaGOAT/commit/010e8594963c489db5b0b02137b91d17beee4879))

- **deps**: Update dependency pytest-asyncio to v0.23.5
  ([`e2df74a`](https://github.com/kantord/SeaGOAT/commit/e2df74a39d6b0b37d136c04328962a0afc9a5f88))

- **deps**: Update dependency python-semantic-release to v9
  ([`955db67`](https://github.com/kantord/SeaGOAT/commit/955db67ce60e4d83268f1c848c86b54c463a9a7a))

- **deps**: Update dependency ruff to v0.2.1
  ([`01f0969`](https://github.com/kantord/SeaGOAT/commit/01f0969a35961483077e0c0863df97e891f96c02))

- **deps**: Update dependency syrupy to v4.6.1
  ([`adcc89a`](https://github.com/kantord/SeaGOAT/commit/adcc89aeea94963fbc35b5f81f2b5fd9ce0ebc02))

- **deps**: Update python-semantic-release/python-semantic-release action to v9
  ([`82b30d4`](https://github.com/kantord/SeaGOAT/commit/82b30d49cd0dff8f586a84c8d720659dd4a2e258))

- **deps**: Update python-semantic-release/python-semantic-release action to v9.0.3
  ([`d917aa6`](https://github.com/kantord/SeaGOAT/commit/d917aa62dd0b406dc8fa335632db0a79c48c22a4))


## v0.47.11 (2024-02-05)

### Bug Fixes

- **deps**: Update dependency waitress to v3
  ([`b55d1ac`](https://github.com/kantord/SeaGOAT/commit/b55d1acd0e3d73a30db25f53fcf9b734b95f57f8))

### Chores

- **deps**: Update dependency locust to v2.22.0
  ([`7eccd49`](https://github.com/kantord/SeaGOAT/commit/7eccd492cc0a465cf5d35a979cea2cc0f2619ee5))


## v0.47.10 (2024-02-04)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.13
  ([`68e67ca`](https://github.com/kantord/SeaGOAT/commit/68e67ca4bd286a48352ae16dd07fd6e699d9ec7d))


## v0.47.9 (2024-02-04)

### Bug Fixes

- **deps**: Update dependency flask to v3.0.2
  ([`0d9f14f`](https://github.com/kantord/SeaGOAT/commit/0d9f14fdac1ba13b2e829f6675b76cd7f31cca19))

### Chores

- **deps**: Update dependency ipython to v8.21.0
  ([`8aa59dc`](https://github.com/kantord/SeaGOAT/commit/8aa59dcb95e82217f2c607a9388addc5fd1d5074))

- **deps**: Update dependency locust to v2.21.0
  ([`5feb615`](https://github.com/kantord/SeaGOAT/commit/5feb615cbf2acae8949289d054065936ce6ba78f))

- **deps**: Update dependency mkdocs-material to v9.5.5
  ([`846a584`](https://github.com/kantord/SeaGOAT/commit/846a58413155e65c481ff674f70519b4dccf9a22))

- **deps**: Update dependency mkdocs-material to v9.5.6
  ([`3e19b14`](https://github.com/kantord/SeaGOAT/commit/3e19b142b85965d5ea705b6e336f53903f96224b))

- **deps**: Update dependency mkdocs-material to v9.5.7
  ([`5dd6b03`](https://github.com/kantord/SeaGOAT/commit/5dd6b03d6e09c20b32b679fc476b9f946fe3ffc4))

- **deps**: Update dependency pyright to v1.1.348
  ([`e19917a`](https://github.com/kantord/SeaGOAT/commit/e19917a50293608c3fb50679c4a1e08e72ef4191))

- **deps**: Update dependency pyright to v1.1.349
  ([`3e16bf9`](https://github.com/kantord/SeaGOAT/commit/3e16bf9d4bc60d4d9c7e2531bf8624ad6ef27416))

- **deps**: Update dependency pytest-asyncio to v0.23.4
  ([`97768af`](https://github.com/kantord/SeaGOAT/commit/97768afb7281daecc8287670c525a65304632550))

- **deps**: Update dependency pytest-sugar to v1
  ([`70d94d9`](https://github.com/kantord/SeaGOAT/commit/70d94d919b67677dd88f73a1871f66f3c55ebeb2))

- **deps**: Update dependency ruff to ^0.2.0
  ([`762dbfe`](https://github.com/kantord/SeaGOAT/commit/762dbfe26c30d0a0ddcec01aa1a9e9f1686d979f))

- **deps**: Update dependency ruff to v0.1.15
  ([`6b3d4c3`](https://github.com/kantord/SeaGOAT/commit/6b3d4c3734ccffea2e5acf17d4e87748cea7e121))

- **deps**: Update dependency seaborn to v0.13.2
  ([`3c0dbee`](https://github.com/kantord/SeaGOAT/commit/3c0dbee512fa05c4a46f8ce1584fdb34cd88b0c1))


## v0.47.8 (2024-01-21)

### Bug Fixes

- **deps**: Update dependency nest-asyncio to v1.6.0
  ([`0ced2a8`](https://github.com/kantord/SeaGOAT/commit/0ced2a8516be4da649aaf2466d20969e08aa9a31))

### Chores

- **deps**: Update dependency pandas to v2.2.0
  ([`6f53c28`](https://github.com/kantord/SeaGOAT/commit/6f53c28aafc6b49a02bc935b76a482526de31d1c))


## v0.47.7 (2024-01-20)

### Bug Fixes

- **deps**: Update dependency jsonschema to v4.21.1
  ([`94daba1`](https://github.com/kantord/SeaGOAT/commit/94daba1625254678ddaa69fd4acaa3bdc1f8727c))

### Chores

- **deps**: Update dependency psutil to v5.9.8
  ([`450bf40`](https://github.com/kantord/SeaGOAT/commit/450bf40ffe9c1731bed62cc3f16b64d63cd219d2))

- **deps**: Update dependency ruff to v0.1.14
  ([`54e9f1c`](https://github.com/kantord/SeaGOAT/commit/54e9f1c44fd2a5fd011d52542ce058c7ab33bae8))


## v0.47.6 (2024-01-19)

### Bug Fixes

- **deps**: Update dependency flask to v3.0.1
  ([`4c86f3e`](https://github.com/kantord/SeaGOAT/commit/4c86f3e03056149113fb94965ca7b3b5ea5147d1))


## v0.47.5 (2024-01-18)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.12
  ([`a3ad549`](https://github.com/kantord/SeaGOAT/commit/a3ad5495f1a326e7a1167b2bca88bb73dc512df3))


## v0.47.4 (2024-01-16)

### Bug Fixes

- **deps**: Update dependency jsonschema to v4.21.0
  ([`4e047d1`](https://github.com/kantord/SeaGOAT/commit/4e047d1b5d355ca21980383001ec4c1982d8f550))

### Chores

- **deps**: Update dependency ipykernel to v6.29.0
  ([`f5c7639`](https://github.com/kantord/SeaGOAT/commit/f5c76398c51d967a56864db4c2deadaa18b3b3aa))

- **deps**: Update dependency pyright to v1.1.347
  ([`084568d`](https://github.com/kantord/SeaGOAT/commit/084568da15fd8082dfb2eacf3286a920438624a2))


## v0.47.3 (2024-01-15)

### Bug Fixes

- **deps**: Update dependency nest-asyncio to v1.5.9
  ([`9fbf445`](https://github.com/kantord/SeaGOAT/commit/9fbf4453fbf7b7e39b2fdb64f40b9bb9cba34f06))

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.4
  ([`215992c`](https://github.com/kantord/SeaGOAT/commit/215992ca99fc3c8f790ce04ae8c8526b60fedcd8))

- **deps**: Update dependency ruff to v0.1.12
  ([`caa0eab`](https://github.com/kantord/SeaGOAT/commit/caa0eab19b6433a1b436644a748ca2a637f778b6))

- **deps**: Update dependency ruff to v0.1.13
  ([`44f33fe`](https://github.com/kantord/SeaGOAT/commit/44f33fe8a63c667882069ca756939827c3b70470))


## v0.47.2 (2024-01-10)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.41
  ([`1fa293c`](https://github.com/kantord/SeaGOAT/commit/1fa293c173ed1e2571b8352ccfbe8a1a7cde70b9))

### Chores

- **deps**: Update dependency ipython to v8.20.0
  ([`aaafb12`](https://github.com/kantord/SeaGOAT/commit/aaafb121f6228b0b14b852f78af2ec1cc838887f))

- **deps**: Update dependency pyright to v1.1.345
  ([`63a0566`](https://github.com/kantord/SeaGOAT/commit/63a056660b2a3a00a59d8072df0ebf507b97de61))


## v0.47.1 (2024-01-04)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.22
  ([`4ac99a5`](https://github.com/kantord/SeaGOAT/commit/4ac99a558615f21b029d9935aacc6ddfa30dd400))

### Chores

- **deps**: Update python-semantic-release/python-semantic-release action to v8.7.2
  ([`303696e`](https://github.com/kantord/SeaGOAT/commit/303696e9bd3a4d6d2fcb4ba6c4148d7fed650ef3))


## v0.47.0 (2024-01-03)

### Chores

- **deps**: Update dependency locust to v2.20.1
  ([`771197a`](https://github.com/kantord/SeaGOAT/commit/771197ae22afc2ae2ab9136807748f5fe66546c4))

- **deps**: Update dependency ruff to v0.1.11
  ([`2e108f7`](https://github.com/kantord/SeaGOAT/commit/2e108f7cf03220ee1f769de123c6e3290e4c506d))

### Features

- Add --vimgrep flag
  ([`ce61174`](https://github.com/kantord/SeaGOAT/commit/ce6117468aedf52faf128853c7d93ce6998a1eb2))


## v0.46.0 (2024-01-01)

### Features

- Explicitly fail when git repo not found
  ([`8759c6d`](https://github.com/kantord/SeaGOAT/commit/8759c6dea92a92ed8b1c17cd4521d6f6c6cd7461))

fixes #485


## v0.45.0 (2024-01-01)

### Chores

- **deps**: Update dependency pyright to v1.1.344
  ([`7aaa5c0`](https://github.com/kantord/SeaGOAT/commit/7aaa5c05b0ae77441ee0d9977fe7b4409d171f49))

- **deps**: Update dependency pytest to v7.4.4
  ([`073b12c`](https://github.com/kantord/SeaGOAT/commit/073b12cab1696d524ffb9ff154ce0c64ce69cae7))

- **deps**: Update dependency pytest-asyncio to v0.23.3
  ([`dbfa291`](https://github.com/kantord/SeaGOAT/commit/dbfa291130c5e62ddd92e328a22af9162cf10ad7))

- **deps**: Update dependency seaborn to v0.13.1
  ([`b08ddd5`](https://github.com/kantord/SeaGOAT/commit/b08ddd58b6691d2407c41cd470566be2c8be25a5))

### Features

- Add endpoint to query files
  ([`1c7a8ae`](https://github.com/kantord/SeaGOAT/commit/1c7a8ae1559ea16b8de74973eb46ede9aab371fe))

fixes #449


## v0.44.0 (2023-12-30)

### Chores

- **deps**: Update dependency ipykernel to v6.28.0
  ([`7af6bed`](https://github.com/kantord/SeaGOAT/commit/7af6bed559794ad173f92e7f7ca5818aadc676ab))

- **deps**: Update dependency pyright to v1.1.343
  ([`d469cd7`](https://github.com/kantord/SeaGOAT/commit/d469cd7497c94e4523dadb660fd1012ac4b2645d))

### Documentation

- Update docs to use the POST endpoint
  ([`66107f1`](https://github.com/kantord/SeaGOAT/commit/66107f132db56e8754ac3fed62892e009477f96c))

### Features

- Remove `query` endpoint in favor of `lines/query`
  ([`73b4e3d`](https://github.com/kantord/SeaGOAT/commit/73b4e3d89179ef7acbe9377ecda1ca244269520d))


## v0.43.0 (2023-12-26)

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.3
  ([`88eb62f`](https://github.com/kantord/SeaGOAT/commit/88eb62fc08c2408b4b0cbb5f4bed50a4073873f7))

### Features

- Allow POST queries
  ([`104657e`](https://github.com/kantord/SeaGOAT/commit/104657e1b01bdaab7f3a81630ca9351c990e5f3d))


## v0.42.1 (2023-12-23)

### Bug Fixes

- **deps**: Update dependency setuptools to v69.0.3
  ([`9b0372c`](https://github.com/kantord/SeaGOAT/commit/9b0372c9805833e175b38ba9851c40577199da1b))


## v0.42.0 (2023-12-23)

### Chores

- **deps**: Update dependency ipython to v8.19.0
  ([`ced0b90`](https://github.com/kantord/SeaGOAT/commit/ced0b90cead2a018f46a56e0865a2fd3c5069c92))

- **deps**: Update dependency python-semantic-release to v8.7.0
  ([`ca7f6bc`](https://github.com/kantord/SeaGOAT/commit/ca7f6bc342281c6bfd345dd1f7e9c2f55dd0e1c7))

- **deps**: Update dependency ruff to v0.1.9
  ([`68e791b`](https://github.com/kantord/SeaGOAT/commit/68e791bb7551bf164a97ebb21a86c89ae4e91cd9))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.7.0
  ([`b288829`](https://github.com/kantord/SeaGOAT/commit/b2888298b361a75ced26a1b544d00dd5510d4752))

### Continuous Integration

- Temporarily disable ci for mac os
  ([`ea77137`](https://github.com/kantord/SeaGOAT/commit/ea771379bf974436aaa37752f917fde16a8fe931))

### Features

- Store different versions of the same file
  ([`1b76f9d`](https://github.com/kantord/SeaGOAT/commit/1b76f9de0ac0203e160004fc9e0e174d85b81fc2))

fixes #226


## v0.41.4 (2023-12-21)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.21
  ([`c87e3a9`](https://github.com/kantord/SeaGOAT/commit/c87e3a91498c5360b445b771e2ff42ee63753f48))

### Chores

- **deps**: Update dependency pyright to v1.1.342
  ([`452b04f`](https://github.com/kantord/SeaGOAT/commit/452b04f1e3442c14f5a77511858da80a4f969de0))

- **deps**: Update dependency python-semantic-release to v8.5.2
  ([`c4622bb`](https://github.com/kantord/SeaGOAT/commit/c4622bb31d66fc4f062896aed7cfa1d25489d60e))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.5.2
  ([`04f92f4`](https://github.com/kantord/SeaGOAT/commit/04f92f48ce2e1c38342fa01777b1b3cad9930c71))


## v0.41.3 (2023-12-19)

### Bug Fixes

- **deps**: Update dependency deepmerge to v1.1.1
  ([`eb621f4`](https://github.com/kantord/SeaGOAT/commit/eb621f4da2f09b56b49505de0154b2e5f7921f6d))

### Chores

- **deps**: Update dependency freezegun to v1.4.0
  ([`87cadc0`](https://github.com/kantord/SeaGOAT/commit/87cadc0152063910bf35425bfbe2d0114f0f8359))

- **deps**: Update dependency psutil to v5.9.7
  ([`bb8b03d`](https://github.com/kantord/SeaGOAT/commit/bb8b03d513c622fe6cbdb1eddd98a4554aec4528))

- **deps**: Update dependency pyright to v1.1.341
  ([`c96f02e`](https://github.com/kantord/SeaGOAT/commit/c96f02e1ca0c1f91e4d62986acf5ab492b563aa7))


## v0.41.2 (2023-12-15)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.20
  ([`7b5d28e`](https://github.com/kantord/SeaGOAT/commit/7b5d28e74ed9bc8f7b8b2fb8d5185c16faf72c8c))

### Chores

- **deps**: Update dependency locust to v2.20.0
  ([`f53f551`](https://github.com/kantord/SeaGOAT/commit/f53f551f1d277c41d9b33e8d50e5072088846161))

- **deps**: Update dependency pyright to v1.1.340
  ([`5f9e638`](https://github.com/kantord/SeaGOAT/commit/5f9e63897f7a59bcd4c4a85e2421bda525edbd35))

- **deps**: Update dependency ruff to v0.1.8
  ([`e987432`](https://github.com/kantord/SeaGOAT/commit/e987432de5fdaae5c997870fae10cd9075b75882))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.5.1
  ([`f936e00`](https://github.com/kantord/SeaGOAT/commit/f936e00e9d1140491f78614e95a3592f19b75d7c))


## v0.41.1 (2023-12-13)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.19
  ([`8bb2a0a`](https://github.com/kantord/SeaGOAT/commit/8bb2a0ad03caf3ad017a187d21e11e4005c36c35))

### Chores

- **deps**: Update dependency mkdocs-material to v9.5.0
  ([`4654aad`](https://github.com/kantord/SeaGOAT/commit/4654aad337df3243b2b57402c65db5ec965ade9b))

- **deps**: Update dependency mkdocs-material to v9.5.1
  ([`8e4fb39`](https://github.com/kantord/SeaGOAT/commit/8e4fb39f68f739d2dd326435820f54a151fbc067))

- **deps**: Update dependency mkdocs-material to v9.5.2
  ([`8021808`](https://github.com/kantord/SeaGOAT/commit/802180806d4d351ea54c060f5fef22b583c4fd2e))

- **deps**: Update dependency pandas to v2.1.4
  ([`3309098`](https://github.com/kantord/SeaGOAT/commit/330909849831c13b766e201229005cb12db7bcfd))

- **deps**: Update dependency pre-commit to v3.6.0
  ([`9f0fd58`](https://github.com/kantord/SeaGOAT/commit/9f0fd5890deb7633c51ff2d92baefe7acb782b9a))

- **deps**: Update dependency python-semantic-release to v8.4.0
  ([`fc9d29d`](https://github.com/kantord/SeaGOAT/commit/fc9d29d774166006bd772fc92c6e27abdcc48409))

- **deps**: Update dependency python-semantic-release to v8.5.0
  ([`2426165`](https://github.com/kantord/SeaGOAT/commit/24261658ee85d2c95a613934f28249e0d5b0646a))

- **deps**: Update dependency python-semantic-release to v8.5.1
  ([`c4c698e`](https://github.com/kantord/SeaGOAT/commit/c4c698ec5f88deb93d9375738c09b0a4c13a126d))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.5.0
  ([`9caabe4`](https://github.com/kantord/SeaGOAT/commit/9caabe43c70946ed8dd4e115d14cb188b26170ef))

### Testing

- Add snapshot testing with a real repository
  ([`f56d076`](https://github.com/kantord/SeaGOAT/commit/f56d0769418afb23c2d71b652f7f5d478fd71b8d))


## v0.41.0 (2023-12-06)

### Chores

- **deps**: Update actions/setup-python action to v5
  ([`d29f989`](https://github.com/kantord/SeaGOAT/commit/d29f989717fadb0cc63147d90c04ed2e2c1ec0c9))

- **deps**: Update dependency pyright to v1.1.339
  ([`9068e42`](https://github.com/kantord/SeaGOAT/commit/9068e422919c949940a7e6dec27b07bd64902e39))

### Features

- Increase rg memory map limit to 500
  ([`2a61fd3`](https://github.com/kantord/SeaGOAT/commit/2a61fd3e8bbeb6947a5442c9f50ef73b57e93dba))


## v0.40.8 (2023-12-05)

### Bug Fixes

- Fix the order in which chunks are analyzed
  ([`b1f20af`](https://github.com/kantord/SeaGOAT/commit/b1f20af0f209a85d8176e2093c4703461daec1a2))

fixes #300

### Chores

- **deps**: Update dependency ruff to v0.1.7
  ([`481b5fb`](https://github.com/kantord/SeaGOAT/commit/481b5fbd0a56a580195a4d6481b6196fb262acd1))

### Refactoring

- Use float based priorities in queues
  ([`d2eeb63`](https://github.com/kantord/SeaGOAT/commit/d2eeb631d13705d50e2a786f485a9fb199e62dde))


## v0.40.7 (2023-12-04)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.18
  ([`1fa56fc`](https://github.com/kantord/SeaGOAT/commit/1fa56fc92159fec93ba1d073297dd2fa844414f1))

### Chores

- **deps**: Update dependency freezegun to v1.3.1
  ([`0ada3ca`](https://github.com/kantord/SeaGOAT/commit/0ada3ca5e7dbdb78f5cc9ee3d9b9a5e03206414f))


## v0.40.6 (2023-12-04)

### Bug Fixes

- **deps**: Update dependency pygments to v2.17.2
  ([`f27e34b`](https://github.com/kantord/SeaGOAT/commit/f27e34b32ce49c13822d76738933e5167e1677a2))

### Chores

- Add benchmark for .40.1
  ([`f873264`](https://github.com/kantord/SeaGOAT/commit/f87326414c87f2f5eee9f49f62cf7a622bde63f1))

- Improve benchmark execution speed
  ([`a7c0189`](https://github.com/kantord/SeaGOAT/commit/a7c0189bd8348d8e412de14dbe628038082593f0))

- **deps**: Update dependency freezegun to v1.3.0
  ([`6d495db`](https://github.com/kantord/SeaGOAT/commit/6d495dbc71116f224abb590229aa0a573f0543ed))

- **deps**: Update dependency ipykernel to v6.27.1
  ([`bcdd8af`](https://github.com/kantord/SeaGOAT/commit/bcdd8af1eddc65df8cf49c67bfe79e5f575967ec))

- **deps**: Update dependency ipython to v8.18.0
  ([#423](https://github.com/kantord/SeaGOAT/pull/423),
  [`232744e`](https://github.com/kantord/SeaGOAT/commit/232744e6006b871205020da0780becf40d183e70))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ipython to v8.18.1
  ([`0de78d8`](https://github.com/kantord/SeaGOAT/commit/0de78d8edcd15b160a6c26dbead79708f3bdbdc4))

- **deps**: Update dependency locust to v2.19.1
  ([`86ff22e`](https://github.com/kantord/SeaGOAT/commit/86ff22ec7dbbd24b9741d7a452393392faa001fe))

- **deps**: Update dependency mkdocs-material to v9.4.11
  ([#420](https://github.com/kantord/SeaGOAT/pull/420),
  [`b5fccdd`](https://github.com/kantord/SeaGOAT/commit/b5fccdd05f41947e839bb8fd542ed6d760088e0d))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.4.12
  ([`d8d52a5`](https://github.com/kantord/SeaGOAT/commit/d8d52a58bcf275411590d155464e5c8c94ed295d))

- **deps**: Update dependency mkdocs-material to v9.4.13
  ([`d275091`](https://github.com/kantord/SeaGOAT/commit/d27509155d3b625050cd0568af1f367eeff39e4f))

- **deps**: Update dependency mkdocs-material to v9.4.14
  ([`58202cb`](https://github.com/kantord/SeaGOAT/commit/58202cba7f0b3b2a048028feee438bb74ad17e86))

- **deps**: Update dependency pyright to v1.1.337
  ([`8e97635`](https://github.com/kantord/SeaGOAT/commit/8e976353460e145f790ec10a55d50d092dbfa95b))

- **deps**: Update dependency pyright to v1.1.338
  ([`6489040`](https://github.com/kantord/SeaGOAT/commit/64890402f7103e41802b32b64383cd199cf0fb17))

- **deps**: Update dependency pytest-asyncio to ^0.23.0
  ([`7e3ccb0`](https://github.com/kantord/SeaGOAT/commit/7e3ccb06220d3a3badf1a5ab6290ece335b7eb76))

- **deps**: Update dependency pytest-asyncio to v0.23.1
  ([`f8ae0af`](https://github.com/kantord/SeaGOAT/commit/f8ae0afa71243571ddbf143a0efd8801f336fc3e))

- **deps**: Update dependency pytest-asyncio to v0.23.2
  ([`ecd5cc7`](https://github.com/kantord/SeaGOAT/commit/ecd5cc75b9a674baa0f6564e4348dd632bc45364))


## v0.40.5 (2023-11-21)

### Bug Fixes

- **deps**: Update dependency pygments to v2.17.1
  ([#408](https://github.com/kantord/SeaGOAT/pull/408),
  [`9fabb60`](https://github.com/kantord/SeaGOAT/commit/9fabb6083fbbe7231b61e1734efc511621f54ab6))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency setuptools to v69.0.2
  ([#415](https://github.com/kantord/SeaGOAT/pull/415),
  [`7b38ac5`](https://github.com/kantord/SeaGOAT/commit/7b38ac560601d35468928ff2eb85e1ff9265182b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency ipykernel to v6.27.0
  ([`bdb879d`](https://github.com/kantord/SeaGOAT/commit/bdb879d4ac31efca2ae1c432c998b4d072d432ee))

- **deps**: Update dependency locust to v2.19.0
  ([#416](https://github.com/kantord/SeaGOAT/pull/416),
  [`196ba49`](https://github.com/kantord/SeaGOAT/commit/196ba49060632c56752a549fc940b5789db3bc54))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.40.4 (2023-11-21)

### Bug Fixes

- **deps**: Update dependency setuptools to v69.0.1
  ([`d70c212`](https://github.com/kantord/SeaGOAT/commit/d70c2126f5e97720e8a13d5cef2efff8dba8a172))

### Chores

- **deps**: Update dependency exceptiongroup to v1.2.0
  ([`a3bd778`](https://github.com/kantord/SeaGOAT/commit/a3bd7788c76b8c0a680c170e6577b35ce7ca48b1))


## v0.40.3 (2023-11-20)

### Bug Fixes

- **deps**: Update dependency setuptools to v69
  ([`1caf455`](https://github.com/kantord/SeaGOAT/commit/1caf455ff73f0e00000f26d518882168054bb8dc))

### Chores

- **deps**: Update dependency locust to v2.18.4
  ([`9bfc705`](https://github.com/kantord/SeaGOAT/commit/9bfc705bccf6db42ac2b1f48fee6b42610cbda9e))

- **deps**: Update dependency matplotlib to v3.8.2
  ([`fa67d59`](https://github.com/kantord/SeaGOAT/commit/fa67d5966f529a3cb8aace506049465646ccc8ce))

- **deps**: Update dependency mkdocs-material to v9.4.10
  ([`ab87ef2`](https://github.com/kantord/SeaGOAT/commit/ab87ef2ac5e78eca4fa98f547f35df5d6f5a6cbe))

- **deps**: Update dependency mkdocs-material to v9.4.9
  ([`21fcfca`](https://github.com/kantord/SeaGOAT/commit/21fcfca21029da54b0e0be988db7a140cf82afb0))

- **deps**: Update dependency ruff to v0.1.6
  ([`d1616f9`](https://github.com/kantord/SeaGOAT/commit/d1616f93744e325cba1e4885f4fc494a787acda4))


## v0.40.2 (2023-11-16)

### Bug Fixes

- **deps**: Update dependency jsonschema to v4.20.0
  ([`0b511a4`](https://github.com/kantord/SeaGOAT/commit/0b511a4fc3faff47e73dfbda3879896863412623))

### Build System

- Remove prompt-toolkit as a dependency
  ([`42f5501`](https://github.com/kantord/SeaGOAT/commit/42f5501d20600fe4bd3e5a179299853534de1e0c))

### Chores

- **deps**: Update dependency locust to v2.18.2
  ([`0681c8d`](https://github.com/kantord/SeaGOAT/commit/0681c8d4d4f39ba05f4e308936fa4a71bac7e144))

- **deps**: Update dependency locust to v2.18.3
  ([`f3753eb`](https://github.com/kantord/SeaGOAT/commit/f3753ebd08109a7ea79fb3f3dbf52214adcd34f6))

- **deps**: Update dependency pandas to v2.1.3
  ([`fd1a920`](https://github.com/kantord/SeaGOAT/commit/fd1a9208819704e4144471d37943f904df9f8c15))

- **deps**: Update dependency pyright to v1.1.336
  ([`ecf1d5c`](https://github.com/kantord/SeaGOAT/commit/ecf1d5cf2b47f226434bbb8c92288566d27547ba))

### Documentation

- Fix typo
  ([`d6bf066`](https://github.com/kantord/SeaGOAT/commit/d6bf06608220736c7ba9cd37ae668fa5fafc0001))

- Fix typos
  ([`b130af3`](https://github.com/kantord/SeaGOAT/commit/b130af3a38a3b5c6c6735d2e5ffc0322e367fb99))

Co-authored-by: Daniel Kantor <git@daniel-kantor.com>


## v0.40.1 (2023-11-10)

### Bug Fixes

- **deps**: Update dependency prompt-toolkit to v3.0.40
  ([`dd823d5`](https://github.com/kantord/SeaGOAT/commit/dd823d54c76b853d0d12e9aced98e62e014cb4ff))

### Refactoring

- Avoid needing query in Result.to_json()
  ([`2bc47c9`](https://github.com/kantord/SeaGOAT/commit/2bc47c978b859cf7fcb1e7b04961c2f9274f817e))

- Avoid passing query string around in method calls
  ([`4549acb`](https://github.com/kantord/SeaGOAT/commit/4549acbdb82d45a15a0b74b461f5bcd538640d80))

- Pass reference to Result class instead of query text
  ([`fd5b1c2`](https://github.com/kantord/SeaGOAT/commit/fd5b1c206cea87605970e766b15224670dce1efa))

- Remove get_results()
  ([`8a95ea8`](https://github.com/kantord/SeaGOAT/commit/8a95ea80a56439e3a73d0f4da6627517bbad2443))

- Remove query() method
  ([`d68be70`](https://github.com/kantord/SeaGOAT/commit/d68be70129f92e527c4651e8457900595b871865))

- Remove query_string attribute from Engine
  ([`5c8ca51`](https://github.com/kantord/SeaGOAT/commit/5c8ca51ca5b977b2384a3178a1a079818baa7e20))

- Rename fetch() to query()
  ([`8e9c2f1`](https://github.com/kantord/SeaGOAT/commit/8e9c2f19661b3f441e9da734115faf3da32c81cc))


## v0.40.0 (2023-11-09)

### Chores

- **deps**: Update dependency ipython to v8.17.2
  ([`12ccf78`](https://github.com/kantord/SeaGOAT/commit/12ccf788a3aedc31c42b71cc0a49c0528b000c83))

- **deps**: Update dependency locust to v2.18.1
  ([`e6dd1fd`](https://github.com/kantord/SeaGOAT/commit/e6dd1fdc39469eb8575552116250c78fa1693604))

- **deps**: Update dependency matplotlib to v3.8.1
  ([`9cb63d5`](https://github.com/kantord/SeaGOAT/commit/9cb63d5f47a2c5812f8f22494d979fcc27804e09))

- **deps**: Update dependency mkdocs-material to v9.4.8
  ([`5bce846`](https://github.com/kantord/SeaGOAT/commit/5bce8461abb3581731398c03bb801f66f43aaed9))

- **deps**: Update dependency pyright to v1.1.334
  ([`8c820c0`](https://github.com/kantord/SeaGOAT/commit/8c820c0fad40d5c5cbf4c0abab5fb30d0aef7032))

- **deps**: Update dependency pyright to v1.1.335
  ([`48aacbb`](https://github.com/kantord/SeaGOAT/commit/48aacbbdb6aa63454536c949b2d67f1ed898f331))

- **deps**: Update dependency pytest-asyncio to ^0.22.0
  ([`f44d218`](https://github.com/kantord/SeaGOAT/commit/f44d2184fc8ea25994dbce4a657a68f8544f2d8e))

- **deps**: Update dependency pytest-testmon to v2.0.15
  ([`ab87457`](https://github.com/kantord/SeaGOAT/commit/ab874578230e5452c23d68e88a330436dfacf066))

- **deps**: Update dependency pytest-testmon to v2.1.0
  ([`56b7805`](https://github.com/kantord/SeaGOAT/commit/56b780581ea885cdc482d2ccd2a15893a8e975d3))

- **deps**: Update dependency ruff to v0.1.4
  ([`437552f`](https://github.com/kantord/SeaGOAT/commit/437552f90649b434b70e3819577a2f1cdad49193))

- **deps**: Update dependency ruff to v0.1.5
  ([`9b87ed2`](https://github.com/kantord/SeaGOAT/commit/9b87ed2a0f175b69a31bd8a3a167f336eaca7a72))

### Features

- Include context lines by default in the HTTP response
  ([#394](https://github.com/kantord/SeaGOAT/pull/394),
  [`3b15b3c`](https://github.com/kantord/SeaGOAT/commit/3b15b3c6de9c21ca4772f9ede7fbb8bf3d0f9b2a))

* feat: include context lines by default in the HTTP response

* feat: set default context to 3


## v0.39.3 (2023-10-30)

### Bug Fixes

- **deps**: Update dependency jsonschema to v4.19.2
  ([#381](https://github.com/kantord/SeaGOAT/pull/381),
  [`b9ec0d5`](https://github.com/kantord/SeaGOAT/commit/b9ec0d5ffae9d207de6062074faf90d99e79946c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- Fix typo in .gitattributes
  ([`66b3abe`](https://github.com/kantord/SeaGOAT/commit/66b3abe9430eb32b74e7b42b8ff63b84bcf892f8))

- Ignore notebooks in github language stats
  ([`6248e1a`](https://github.com/kantord/SeaGOAT/commit/6248e1a665597b254c397454311dcd13e3b82ad4))

- **deps**: Update dependency ipython to v8.17.1
  ([#382](https://github.com/kantord/SeaGOAT/pull/382),
  [`6a13f8f`](https://github.com/kantord/SeaGOAT/commit/6a13f8fdbdf560b6c8dea121f1a33cd87729958b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency locust to v2.18.0
  ([#376](https://github.com/kantord/SeaGOAT/pull/376),
  [`9200296`](https://github.com/kantord/SeaGOAT/commit/9200296d89b20b9bc82911a8eed814891fca4b8a))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.4.7
  ([`f05043d`](https://github.com/kantord/SeaGOAT/commit/f05043d4cc6b91e5e1c643f5254f1f4592f3bf06))

- **deps**: Update dependency pandas to v2.1.2
  ([`9b1ce59`](https://github.com/kantord/SeaGOAT/commit/9b1ce596b3338ad05caf3a34e236e1406f254423))

- **deps**: Update dependency ruff to v0.1.3
  ([`ccc8033`](https://github.com/kantord/SeaGOAT/commit/ccc80330fdaa062648df9dc2955c5d4a22fd5500))

### Code Style

- Fix code formatting issues
  ([`82a6ef5`](https://github.com/kantord/SeaGOAT/commit/82a6ef50bc0c1f06473e010b31c335e0aa0bbd73))

### Documentation

- Fix typo
  ([`97512f7`](https://github.com/kantord/SeaGOAT/commit/97512f74f4b968bdb14ff62c24981dc945956e55))

esimation -> estimation in FAQ section

- Small fixes and improvements
  ([`610014e`](https://github.com/kantord/SeaGOAT/commit/610014e163e23f3d5183ac3406d400348f3f7474))


## v0.39.2 (2023-10-26)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.10
  ([`77adbe5`](https://github.com/kantord/SeaGOAT/commit/77adbe533c827499fd6f2bd5df836d1ba5479b61))

### Chores

- Exclude benchmark in git attributes
  ([`a5211ab`](https://github.com/kantord/SeaGOAT/commit/a5211abc7964cb4b93b754f8f5f878b9906bc70b))

- Fix ruff configuration
  ([`46afbc8`](https://github.com/kantord/SeaGOAT/commit/46afbc8fe0c2d99f251b74ad6688809a3dbc341f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- Replace black & pylint with ruff in pre-commit
  ([#359](https://github.com/kantord/SeaGOAT/pull/359),
  [`f6a087a`](https://github.com/kantord/SeaGOAT/commit/f6a087a9e4f3f6829c9281f31e18111f00c73cac))

* Replace `black` with `ruff` in pre-commit

To improve performance and simplify pre-commit

Signed-off-by: Oscar <71343264+0scvr@users.noreply.github.com>

* Replace `pylint` with `ruff` in pre-commit

* Remove `pylint: disable` directives

They are no longer needed since pylint was replaced with ruff.

---------

- **deps**: Update dependency pyright to v1.1.333
  ([#365](https://github.com/kantord/SeaGOAT/pull/365),
  [`d274241`](https://github.com/kantord/SeaGOAT/commit/d274241886c4d96323334ae44a941a804ceecf91))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency ruff to v0.1.2 ([#368](https://github.com/kantord/SeaGOAT/pull/368),
  [`b78c29d`](https://github.com/kantord/SeaGOAT/commit/b78c29d6c7461460e6bce1f0a31195897d60d672))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.39.1 (2023-10-25)

### Bug Fixes

- Add failure message when checking for updates
  ([#362](https://github.com/kantord/SeaGOAT/pull/362),
  [`09a7c48`](https://github.com/kantord/SeaGOAT/commit/09a7c4804546b51fd2523439ce61d134332faae7))

### Chores

- **deps**: Update dependency ipykernel to v6.26.0
  ([`d82f444`](https://github.com/kantord/SeaGOAT/commit/d82f444c4d7b6ae66b7c60ccb973bbdb6ff48fab))

- **deps**: Update dependency pytest to v7.4.3
  ([`ed426ad`](https://github.com/kantord/SeaGOAT/commit/ed426ad8663207bf14addbdca8b5b8bbaf3545c6))

- **deps**: Update dependency syrupy to v4.6.0
  ([`b872527`](https://github.com/kantord/SeaGOAT/commit/b872527350dd37774eee85133881c616ac6d662f))


## v0.39.0 (2023-10-24)

### Chores

- Fix poetry.lock
  ([`5804925`](https://github.com/kantord/SeaGOAT/commit/58049258198994008476b5f7bae579022cb570b4))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.3.0
  ([`967ebcd`](https://github.com/kantord/SeaGOAT/commit/967ebcd6b97fdd8aa61458ef34f85777b10e3f14))

### Features

- Include score for code blocks
  ([`236d983`](https://github.com/kantord/SeaGOAT/commit/236d98339566b8db0a0e65e9c5f459bd19f0e759))


## v0.38.0 (2023-10-23)

### Features

- Merge almost contiguous code blocks
  ([`6b94347`](https://github.com/kantord/SeaGOAT/commit/6b94347e59a4b7e62c73211c060bc9ce486b28b0))


## v0.37.0 (2023-10-23)

### Chores

- Add more benchmark examples
  ([`aaf8c71`](https://github.com/kantord/SeaGOAT/commit/aaf8c7100c408b1e7b3503b7892a1bfd8dd56936))

- Add more charts to benchmark
  ([`0ca1beb`](https://github.com/kantord/SeaGOAT/commit/0ca1beb613de1b5f1cb94a4d4be1dc66e1578d41))

- Fix bugs in the benchmark
  ([`5d9cf14`](https://github.com/kantord/SeaGOAT/commit/5d9cf14a9bbcb6de133cd16dffe72694d6e22f6b))

- **deps**: Update actions/checkout digest to b4ffde6
  ([`3b9206c`](https://github.com/kantord/SeaGOAT/commit/3b9206c8a2da3c29df033dacea12d6e6172daf34))

- **deps**: Update dependency pylint to v3.0.2
  ([`a1c3b2f`](https://github.com/kantord/SeaGOAT/commit/a1c3b2f1a7ff9ddcd49147e5b8558f3d238225cc))

- **deps**: Update dependency pytest-mock to v3.12.0
  ([`a6147f7`](https://github.com/kantord/SeaGOAT/commit/a6147f78fcf1662b88fa12a85073ca781e1bfab2))

### Features

- Filter stop words from regex results
  ([`fae7f55`](https://github.com/kantord/SeaGOAT/commit/fae7f555551948e93c48a2d367599b903957d561))

* chore: add -C1 results to the benchmarks

* feat: filter stop words from regex results

* chore: add more benchmark results


## v0.36.3 (2023-10-18)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.40
  ([`1c69a8e`](https://github.com/kantord/SeaGOAT/commit/1c69a8e45a1bbd0b800f47366793e4cbf19f4cb1))

### Chores

- Compare different runs in the benchmark
  ([`8c5cfe8`](https://github.com/kantord/SeaGOAT/commit/8c5cfe8fb5ebb62d5830d6c55bccc1a35c64b000))

* chore: compare all benchmark runs together

* chore: show different benchmark table for each project

* chore: add chance by line # charts to benchmark

- **deps**: Update dependency black to v23.10.0
  ([`4984918`](https://github.com/kantord/SeaGOAT/commit/4984918ea7b6f6896b6fba47fbb5f0020f2022d3))

- **deps**: Update dependency pyright to v1.1.332
  ([`a3c7436`](https://github.com/kantord/SeaGOAT/commit/a3c7436062fd209a1fec4754d0a32a36872eaeef))

- **deps**: Update dependency pytest-testmon to v2.0.13
  ([`d451374`](https://github.com/kantord/SeaGOAT/commit/d45137417a1b800b94ef14ebdc05cf87e66c81ba))

### Documentation

- Add example for setting ONNX execution provider for ONNX model
  ([`7470879`](https://github.com/kantord/SeaGOAT/commit/747087951ea8f0030497dc96d30c35465c3337c6))

* docs: cadded example for setting ONNX execution provider for ONNX model

* docs: typo

* fixed typo in yaml config

* docs: formatting


## v0.36.2 (2023-10-17)

### Chores

- Add more benchmark examples
  ([`912bcae`](https://github.com/kantord/SeaGOAT/commit/912bcae0873a8d86427a7025362f89926fa5de6f))

.

- Allow comparing different test runs in benchmarks
  ([`0b57f4f`](https://github.com/kantord/SeaGOAT/commit/0b57f4f6cbef5167d27d66a41ae37c03b439f968))

- Benchmark chance of correct result by line N
  ([`c15ab6e`](https://github.com/kantord/SeaGOAT/commit/c15ab6edb9b1c3752a3fecfac5c3e3e061b20e69))

- Store benchmark results in yaml files
  ([`d3de9e8`](https://github.com/kantord/SeaGOAT/commit/d3de9e8851733d2381c32099075164f7cea8dbcc))

### Performance Improvements

- Avoid full repo analysis when no changes detected
  ([`f92b887`](https://github.com/kantord/SeaGOAT/commit/f92b887191f8f22434d6a701c99d8a5eb0433444))


## v0.36.1 (2023-10-17)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.38
  ([`4debdbe`](https://github.com/kantord/SeaGOAT/commit/4debdbed8044a8fa66612fb3089ee257ec4e6908))

### Chores

- Add benchmark script
  ([`ad38794`](https://github.com/kantord/SeaGOAT/commit/ad38794c72344ab75cd37cece190202312241200))


## v0.36.0 (2023-10-16)

### Chores

- **deps**: Update dependency mkdocs-material to v9.4.6
  ([`d69a831`](https://github.com/kantord/SeaGOAT/commit/d69a831fa2fb60bd9baf50b7afcf03ae8f0f45bc))

- **deps**: Update dependency pre-commit to v3.5.0
  ([`795ce28`](https://github.com/kantord/SeaGOAT/commit/795ce28f3fe2cb8c71bc2df6e74d03f59b4364f9))

- **deps**: Update dependency psutil to v5.9.6
  ([`72bf680`](https://github.com/kantord/SeaGOAT/commit/72bf68013527fd8aa151816125ce1ff0c9bddf29))

- **deps**: Update dependency python-semantic-release to v8.1.2
  ([`bc160b5`](https://github.com/kantord/SeaGOAT/commit/bc160b519f7c2cd57699acb047bbe3e4ff3732ca))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.1.2
  ([`c21b3ff`](https://github.com/kantord/SeaGOAT/commit/c21b3ffd2440913f24dee53090eca3f5495f7a61))

### Features

- Allow users to customize the embedding function in chroma
  ([#295](https://github.com/kantord/SeaGOAT/pull/295),
  [`fe2dfc8`](https://github.com/kantord/SeaGOAT/commit/fe2dfc83fa49b95c37b33cbe8023449a03fa8c79))

* init implementation testing OpenVINO ONNX execution provider

* testing config value passing

* Updated schema

* fixed the schema

* fixed json error

* fixed typo

* check if provider is set if it is pass the config value to the embedding function

* check that provider is in onnx list of providers

* check if provide provider exists

* Test for user defined ONNX execution provider; Removed print statements;

* linting

* Removed instance variable to make CI/CD happy

* Move to developer dependency

* Load config in the chroma file, load test properly

* feat: simplify config structure

* docs: document embedding function configuration

* removed dev dep

* chore: fix lockfile

---------

Co-authored-by: Ashish Datta <ashishdatta@Ashishs-MacBook-Air.local>

Co-authored-by: Daniel Kantor <git@daniel-kantor.com>


## v0.35.9 (2023-10-13)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.9
  ([`b807ae7`](https://github.com/kantord/SeaGOAT/commit/b807ae72bc594ef1895961fea4e5d3dd2dd60c41))

### Chores

- **deps**: Update dependency pyright to v1.1.331
  ([`f5773ed`](https://github.com/kantord/SeaGOAT/commit/f5773ed357fc7d0902d939a5186a3b51d61c0c7d))


## v0.35.8 (2023-10-10)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.8
  ([`5ea3e8b`](https://github.com/kantord/SeaGOAT/commit/5ea3e8beacbe8d1e0442a7de4395ffa844899a0d))


## v0.35.7 (2023-10-10)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.14
  ([`7a7679d`](https://github.com/kantord/SeaGOAT/commit/7a7679da722289e6fbcf3ed2fc95f9a8915ef102))

### Chores

- Add locustfile
  ([`cd52d44`](https://github.com/kantord/SeaGOAT/commit/cd52d44eed22811a9f553523db45b52c453bc460))

- **deps**: Update dependency mkdocs-material to v9.4.5
  ([`5c7da06`](https://github.com/kantord/SeaGOAT/commit/5c7da06285714f6d987e5e6122f13a1c87f457da))

### Refactoring

- Extract format_results
  ([`8b78a2b`](https://github.com/kantord/SeaGOAT/commit/8b78a2b3bd7fe8401d4f7faf178a615405119a01))

- Extract get_metadata_and_distance_from_chromadb_result
  ([`58b6594`](https://github.com/kantord/SeaGOAT/commit/58b65940d6e7148948582991adb5d549726a2048))

- Remove unnecessary list
  ([`c26d985`](https://github.com/kantord/SeaGOAT/commit/c26d9856bd4d34607ced4ee9b146fc47022efb1d))


## v0.35.6 (2023-10-08)

### Bug Fixes

- **deps**: Update dependency flask to v3
  ([`21a633c`](https://github.com/kantord/SeaGOAT/commit/21a633c8d554c640540280f592d1fd1d8a17db8c))

### Refactoring

- Extract _generate_cache_lines
  ([`2a96ad6`](https://github.com/kantord/SeaGOAT/commit/2a96ad6ac829e77ac202ca0ba659594ff2a67b3d))

- Extract _iterate_lines_to_cache
  ([`47d1357`](https://github.com/kantord/SeaGOAT/commit/47d13579dda3281435b1212ea0552b53579cb54e))


## v0.35.5 (2023-10-08)

### Chores

- **deps**: Update dependency pyright to v1.1.330
  ([#305](https://github.com/kantord/SeaGOAT/pull/305),
  [`58a2325`](https://github.com/kantord/SeaGOAT/commit/58a2325f5e2419dfc7aa9a84b26bb5c11a5ddb98))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#306](https://github.com/kantord/SeaGOAT/pull/306),
  [`fb9a076`](https://github.com/kantord/SeaGOAT/commit/fb9a0764e93914a1224ce4e823755776bc819856))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#307](https://github.com/kantord/SeaGOAT/pull/307),
  [`401641e`](https://github.com/kantord/SeaGOAT/commit/401641e351d9d8c8247733b49267046c2c5fbab1))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#309](https://github.com/kantord/SeaGOAT/pull/309),
  [`e7caea4`](https://github.com/kantord/SeaGOAT/commit/e7caea44ba7facb94fb14aa985e7dde59c4d85e2))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#311](https://github.com/kantord/SeaGOAT/pull/311),
  [`0de8cef`](https://github.com/kantord/SeaGOAT/commit/0de8cef2bff7f4fcb95f0008eeb0c4b5b5e4f786))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#312](https://github.com/kantord/SeaGOAT/pull/312),
  [`6d21da3`](https://github.com/kantord/SeaGOAT/commit/6d21da39dfb40c2de6eb241b12b424a3c1ca7198))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#313](https://github.com/kantord/SeaGOAT/pull/313),
  [`300e5b2`](https://github.com/kantord/SeaGOAT/commit/300e5b25862d9fd7cef97a67c4145bd57a78052b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pyright to v1.1.330
  ([#314](https://github.com/kantord/SeaGOAT/pull/314),
  [`8dfa755`](https://github.com/kantord/SeaGOAT/commit/8dfa75517afdccbc96206468868ffde746e5b67b))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pytest-timeout to v2.2.0
  ([#310](https://github.com/kantord/SeaGOAT/pull/310),
  [`8d4bd84`](https://github.com/kantord/SeaGOAT/commit/8d4bd84591fc9399ef256553a63cf0e3fe1b7ce3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Performance Improvements

- Cache files for ripgrep and avoid parsing JSON
  ([`5fc14fc`](https://github.com/kantord/SeaGOAT/commit/5fc14fcd2aa05a254d516d53000bab3f220a21c8))

- Reduce the need for lru_cache
  ([`0968c50`](https://github.com/kantord/SeaGOAT/commit/0968c5019e210ceeccd38be08ba56d00cc0a8ecd))

### Testing

- Allow counting total time with timed_block
  ([`be9c046`](https://github.com/kantord/SeaGOAT/commit/be9c046fa562ed875a066282be46bd8e384cb3fe))


## v0.35.4 (2023-10-07)

### Chores

- **deps**: Update dependency pyright to v1.1.330
  ([#299](https://github.com/kantord/SeaGOAT/pull/299),
  [`f48405f`](https://github.com/kantord/SeaGOAT/commit/f48405ffc2a45b235b26e1fb5d72e5846e25e9f7))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Performance Improvements

- Speed up initial scan
  ([`ff0e31e`](https://github.com/kantord/SeaGOAT/commit/ff0e31e1b1a0c116736d75b63baf6b0fafedc07f))

Speed up initial scan by exiting from the loop early if the line already contains more than 3
  alphanumerical characters.

### Testing

- Add tool for timing parts of the code
  ([`1037051`](https://github.com/kantord/SeaGOAT/commit/10370513f8890f96a01182ecdd327a2fab7a9df8))


## v0.35.3 (2023-10-07)

### Performance Improvements

- Further optimization of result formatting ([#298](https://github.com/kantord/SeaGOAT/pull/298),
  [`8cb5574`](https://github.com/kantord/SeaGOAT/commit/8cb5574e41eb987b19e2eb5af5984844f2063df5))


## v0.35.2 (2023-10-06)

### Chores

- **deps**: Update dependency ipython to v8.16.0
  ([`88d471f`](https://github.com/kantord/SeaGOAT/commit/88d471f863a6c7439d0101fde36abf5c10135319))

- **deps**: Update dependency ipython to v8.16.1
  ([`33a0323`](https://github.com/kantord/SeaGOAT/commit/33a0323aa83fb8d9bcf3974bdd1197146445b5aa))

- **deps**: Update dependency mkdocs-material to v9.4.3
  ([#288](https://github.com/kantord/SeaGOAT/pull/288),
  [`153a127`](https://github.com/kantord/SeaGOAT/commit/153a127cc532364b84768f740a0ef040c80922ce))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency mkdocs-material to v9.4.4
  ([`7d52d54`](https://github.com/kantord/SeaGOAT/commit/7d52d54388b70abd9f722bb33484e258b200deba))

- **deps**: Update dependency pylint to v2.17.7
  ([`947ae04`](https://github.com/kantord/SeaGOAT/commit/947ae0456809cbb493d2c90b3534fd2c803b0815))

- **deps**: Update dependency pylint to v3
  ([`6b7f288`](https://github.com/kantord/SeaGOAT/commit/6b7f288d2ad131f9bebb16e3c326e5034db712de))

- **deps**: Update dependency pylint to v3.0.1
  ([`511f01f`](https://github.com/kantord/SeaGOAT/commit/511f01fd56b49dae55b69d36b0e83a2a206466f4))

### Documentation

- Add CODE_OF_CONDUCT.md
  ([`02cd682`](https://github.com/kantord/SeaGOAT/commit/02cd6826a43f5c03caaea1527fa71094fcff6c71))

- Add CONTRIBUTING.md
  ([`44ab255`](https://github.com/kantord/SeaGOAT/commit/44ab255369783fb963ea3107e47f67cb49090fd7))

- Add contribution info to developer docs ([#276](https://github.com/kantord/SeaGOAT/pull/276),
  [`b52b565`](https://github.com/kantord/SeaGOAT/commit/b52b565297b08e8021c03a8eb7846497cf09a2e1))

- Add developer documentation
  ([`0356687`](https://github.com/kantord/SeaGOAT/commit/0356687f2cebd9a14c834d0a11ce9f12f77e60b9))

- Add note about contribution licensing
  ([`aff116b`](https://github.com/kantord/SeaGOAT/commit/aff116bee7397466165a9cf31f4689978b321c2f))

- Add social image
  ([`b5756ec`](https://github.com/kantord/SeaGOAT/commit/b5756ec53378bd3310d656ac9925fe9cf5acc54f))

- Document auto formatting
  ([`6aa4663`](https://github.com/kantord/SeaGOAT/commit/6aa46631dc8420296b1a63b18297cb99db3a3a7a))

- Fix typo ([#279](https://github.com/kantord/SeaGOAT/pull/279),
  [`a4be2e2`](https://github.com/kantord/SeaGOAT/commit/a4be2e260fb3ae279f868c00fa28e9fa4f8a38f7))

- Fix typo in readme
  ([`6a86568`](https://github.com/kantord/SeaGOAT/commit/6a86568ea9e1366d6bf4e41d8dc6bf24c30773c0))

langauges -> languages

- Remove duplicated contributig section ([#278](https://github.com/kantord/SeaGOAT/pull/278),
  [`ed0fd5b`](https://github.com/kantord/SeaGOAT/commit/ed0fd5b63c29a98662f2fd8d22c377565dea8d07))

### Performance Improvements

- Improve performance for larger repositories
  ([`585729e`](https://github.com/kantord/SeaGOAT/commit/585729e667fce63a8bc46eb662b784588680cc16))

* chore: decrease queue get timeout

* perf: avoid checking for new files too often

* perf: cache regex-based sorting

### Refactoring

- Add type checking to server info logic
  ([`e042617`](https://github.com/kantord/SeaGOAT/commit/e0426173f947f956838177e76449ace0d43d172e))


## v0.35.1 (2023-09-28)

### Bug Fixes

- Display files correctly when remote server is divergent
  ([`f852e06`](https://github.com/kantord/SeaGOAT/commit/f852e069193effa387f49566abe31f3f14ee1bb3))

### Refactoring

- Extract result filtering to separate functions
  ([`ea0cf79`](https://github.com/kantord/SeaGOAT/commit/ea0cf79f8019cbb5c1472178f6e8172530a775ca))


## v0.35.0 (2023-09-28)

### Bug Fixes

- Make config file checking more accurate
  ([`92167b7`](https://github.com/kantord/SeaGOAT/commit/92167b7b8f8c822813df60a627631355077654c1))

### Chores

- **deps**: Update dependency pyright to v1.1.329
  ([`b4f81c1`](https://github.com/kantord/SeaGOAT/commit/b4f81c16932bcb9d373b67feb7e517062ffa214b))

### Continuous Integration

- Set up code coverage ([#263](https://github.com/kantord/SeaGOAT/pull/263),
  [`12b4145`](https://github.com/kantord/SeaGOAT/commit/12b41458edf415e147eb0cd793f1676a69afeb74))

### Features

- Support ignoring files that are not gitignored
  ([`bb6e53f`](https://github.com/kantord/SeaGOAT/commit/bb6e53f64ce61db442b0860855c72717761fe055))

### Refactoring

- Remove ripgrepy as a dependency
  ([`b9a5847`](https://github.com/kantord/SeaGOAT/commit/b9a5847db11352caa2e8776c2c3f8e8257ba6b65))

### Testing

- Join server processes
  ([`b63865b`](https://github.com/kantord/SeaGOAT/commit/b63865b62f8d21701a72f1f976444662581c3f96))

- Normalize path in seagoat to support '.'
  ([`f035203`](https://github.com/kantord/SeaGOAT/commit/f035203f498d1bc4a9873e306c5f2e96acbf0f75))

tests #125

- Remove redundant sleep()
  ([`6c48425`](https://github.com/kantord/SeaGOAT/commit/6c484258fab9504d603b07bb587a3fbe77c1bf0d))


## v0.34.0 (2023-09-27)

### Chores

- **deps**: Update dependency pyright to v1.1.328
  ([`03d49bf`](https://github.com/kantord/SeaGOAT/commit/03d49bfd00b2ebc74e778dc03bdef86994634459))

### Documentation

- Fix configuration docs link in readme.md
  ([`0d61332`](https://github.com/kantord/SeaGOAT/commit/0d613325b0e37abfdb7279741e7633d3ea70ca44))

### Features

- Allow cli to connect to a remote server ([#262](https://github.com/kantord/SeaGOAT/pull/262),
  [`86b12e9`](https://github.com/kantord/SeaGOAT/commit/86b12e9bc8130cd551ef34b9a8974749d1df8259))

fixes #236


## v0.33.0 (2023-09-26)

### Chores

- **deps**: Update dependency python-semantic-release to v8.1.1
  ([#258](https://github.com/kantord/SeaGOAT/pull/258),
  [`b077c39`](https://github.com/kantord/SeaGOAT/commit/b077c39ef8f57db90ad2e5bb59d7d2ff10ee9118))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Features

- Support config files
  ([`6f337ce`](https://github.com/kantord/SeaGOAT/commit/6f337cec49a4b1d242d8d0fa14f1ede78a0b90b1))

* feat: allow users to create repo-wide configuration

* feat: support global config files

* feat: allow overriding global config from repo config

* feat: allow configuring port via config file


## v0.32.2 (2023-09-25)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.13
  ([#257](https://github.com/kantord/SeaGOAT/pull/257),
  [`3b8fdb5`](https://github.com/kantord/SeaGOAT/commit/3b8fdb516c081effc59cee202226e8bec20ecb97))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.32.1 (2023-09-25)

### Bug Fixes

- Avoid crashing because of misdetected encoding
  ([#255](https://github.com/kantord/SeaGOAT/pull/255),
  [`5d471ea`](https://github.com/kantord/SeaGOAT/commit/5d471eabcb0959762513e72901b35308c7906fa1))

fixes #250

### Chores

- **deps**: Update dependency mkdocs-material to v9.4.2
  ([#253](https://github.com/kantord/SeaGOAT/pull/253),
  [`559ba1d`](https://github.com/kantord/SeaGOAT/commit/559ba1d4c9b32126cd58639afe3bd4e8cbc2098d))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency pylint to v2.17.6
  ([#254](https://github.com/kantord/SeaGOAT/pull/254),
  [`b04a361`](https://github.com/kantord/SeaGOAT/commit/b04a361bc46978a604526d22f6f1da7bf97cc7b5))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.32.0 (2023-09-25)

### Features

- Penalize text files compared to code files ([#252](https://github.com/kantord/SeaGOAT/pull/252),
  [`c79a6fa`](https://github.com/kantord/SeaGOAT/commit/c79a6fa2e06921fca68781e3d553899effb10829))


## v0.31.0 (2023-09-24)

### Features

- Include cache folders in server info JSON ([#249](https://github.com/kantord/SeaGOAT/pull/249),
  [`3bdc226`](https://github.com/kantord/SeaGOAT/commit/3bdc226f5ec0909ed875f57573c3e9d04b193f2a))


## v0.30.2 (2023-09-24)

### Bug Fixes

- Don't crash when ripgrep finds an uncached file
  ([#248](https://github.com/kantord/SeaGOAT/pull/248),
  [`4fe3c60`](https://github.com/kantord/SeaGOAT/commit/4fe3c60095240e5a7d7b1d2617ef33c219dd2a36))

partially or fully fixes #226


## v0.30.1 (2023-09-24)

### Bug Fixes

- Avoid crashing when file no longer exists ([#247](https://github.com/kantord/SeaGOAT/pull/247),
  [`d85231a`](https://github.com/kantord/SeaGOAT/commit/d85231a9647052c773fb7c38dc618b3e46298f81))

fixes #245


## v0.30.0 (2023-09-24)

### Features

- Detect file encoding to support encodings other than UTF-8
  ([`3b889bc`](https://github.com/kantord/SeaGOAT/commit/3b889bc43a5464f457a461b321f3bf851e75d6cc))

* Try to ignore binary files

* Fix typo in README

* fix: always detect a file encoding

* test: test that other encodings are supported

* add FileReader

* docs: document list of supported character encodings

---------

Co-authored-by: Daniel Kantor <git@daniel-kantor.com>


## v0.29.3 (2023-09-23)

### Bug Fixes

- Support Windows file paths ([#234](https://github.com/kantord/SeaGOAT/pull/234),
  [`fe11547`](https://github.com/kantord/SeaGOAT/commit/fe11547432240fa6d0dab41894bee34fc054cf6a))

### Chores

- **deps**: Update actions/checkout digest to 8ade135
  ([#242](https://github.com/kantord/SeaGOAT/pull/242),
  [`6e774aa`](https://github.com/kantord/SeaGOAT/commit/6e774aad53d29eae0bb289554db4d1d6578ee17f))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.29.2 (2023-09-23)

### Bug Fixes

- Support commit messages that contain :::
  ([`2a2df42`](https://github.com/kantord/SeaGOAT/commit/2a2df42cd84ebd4be9484a1c2a2c87903d7304b1))

* Fix exception in repositories with commits containing ':::' in commit message

Setting [maxsplit](https://docs.python.org/3/library/stdtypes.html#str.split).

The following exception was thrown:

``` Exception in thread Thread-1 (_worker_function): Traceback (most recent call last): File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/queue/base_queue.py",
  line 76, in _worker_function task = self._task_queue.get(timeout=1)
  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ File "/usr/lib/python3.11/queue.py", line 179, in get raise Empty
  _queue.Empty

During handling of the above exception, another exception occurred:

Traceback (most recent call last): File "/usr/lib/python3.11/threading.py", line 1038, in
  _bootstrap_inner self.run() File "/usr/lib/python3.11/threading.py", line 975, in run
  self._target(*self._args, **self._kwargs) File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/queue/base_queue.py",
  line 81, in _worker_function self.handle_maintenance(context) File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/queue/task_queue.py",
  line 50, in handle_maintenance remaining_chunks_to_analyze =
  context["seagoat_engine"].analyze_codebase( ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/engine.py", line 82, in
  analyze_codebase self.repository.analyze_files() File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/repository.py", line
  46, in analyze_files current_commit_info = parse_commit_info(line) ^^^^^^^^^^^^^^^^^^^^^^^ File
  "/home/user/.local/pipx/venvs/seagoat/lib/python3.11/site-packages/seagoat/repository.py", line
  12, in parse_commit_info commit_hash, date_str, author, commit_subject = raw_line.split(":::")
  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ ValueError: too many values to unpack (expected 4)
  ```

* Test commit messages with three or more colons

* style: fix code style issues

---------

Co-authored-by: Daniel Kantor <git@daniel-kantor.com>

### Chores

- **deps**: Update dependency mkdocs-material to v9.4.1
  ([#239](https://github.com/kantord/SeaGOAT/pull/239),
  [`3af3112`](https://github.com/kantord/SeaGOAT/commit/3af311251506f5d99f319b493f20a258e2625e4c))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>


## v0.29.1 (2023-09-22)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.37
  ([#237](https://github.com/kantord/SeaGOAT/pull/237),
  [`28e3c2d`](https://github.com/kantord/SeaGOAT/commit/28e3c2d21b601feb66cdf808fe0c7f79768cfc04))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Chores

- **deps**: Update dependency mkdocs-material to v9.4.0
  ([#235](https://github.com/kantord/SeaGOAT/pull/235),
  [`4b6e74a`](https://github.com/kantord/SeaGOAT/commit/4b6e74a06bf8ff02c0ca2a4e0c4df963d42636ea))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Documentation

- Document why SeaGOAT is not maxing out CPU ([#233](https://github.com/kantord/SeaGOAT/pull/233),
  [`2499b6b`](https://github.com/kantord/SeaGOAT/commit/2499b6b2e1965299b1b514dbebd40b47906e198e))


## v0.29.0 (2023-09-20)

### Features

- Support .cc and .cxx files
  ([`8ebd516`](https://github.com/kantord/SeaGOAT/commit/8ebd516b456d6655c7ba07b575bfdb19e919c5a5))

* added support for alternative C++ extension (cc)

* modified readme to reflect that .cc extension is supported

* .cxx for C++ also


## v0.28.0 (2023-09-20)

### Chores

- **deps**: Update dependency mkdocs-material to v9.3.2
  ([#217](https://github.com/kantord/SeaGOAT/pull/217),
  [`c444f9e`](https://github.com/kantord/SeaGOAT/commit/c444f9edfd496872b80d1e4d665596d77e5db8b3))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v8.1.1
  ([#219](https://github.com/kantord/SeaGOAT/pull/219),
  [`1b581e3`](https://github.com/kantord/SeaGOAT/commit/1b581e32546321d2ed04bd8c030b355c1fa3ac01))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

### Documentation

- Add notice about me looking for a job
  ([`05b4805`](https://github.com/kantord/SeaGOAT/commit/05b4805765b293b0c3b8a2caa14c3124da113bf0))

* Update README.md

* docs: small grammar fix

- Fix URL for Bat ([#221](https://github.com/kantord/SeaGOAT/pull/221),
  [`55c3ab3`](https://github.com/kantord/SeaGOAT/commit/55c3ab3bb3f2130e4b213656cc27b906dd31279d))

### Features

- Support more programming languages
  ([`634b129`](https://github.com/kantord/SeaGOAT/commit/634b129f2e38ed58c57697842cfa08299bd4d07c))

this is an empty commit to trigger a release after this malformed commit message:
  https://github.com/kantord/SeaGOAT/commit/5b33c3eff26e6d8c157c6cac6d2524fc9bc8f06a


## v0.27.2 (2023-09-20)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.12
  ([`73f7826`](https://github.com/kantord/SeaGOAT/commit/73f78265aad6c75974697c300a67f6352d425902))


## v0.27.1 (2023-09-19)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.11
  ([`a2f494c`](https://github.com/kantord/SeaGOAT/commit/a2f494ceaad9481f8aa22d9fd37c03e3c53d4aa0))

### Documentation

- Document query API
  ([`08f8cee`](https://github.com/kantord/SeaGOAT/commit/08f8cee0998ecd86ce55f19a235ad5c577297a25))


## v0.27.0 (2023-09-18)

### Features

- Include isRunning for server-info
  ([`023ea85`](https://github.com/kantord/SeaGOAT/commit/023ea85ca4f7c40b5c27fb609b45a3612e2e661f))


## v0.26.0 (2023-09-18)

### Features

- Allow getting list of servers as JSON
  ([`21ff638`](https://github.com/kantord/SeaGOAT/commit/21ff638f517f64256460ca37c9c09dc20898dbec))


## v0.25.1 (2023-09-17)

### Bug Fixes

- **deps**: Update dependency nest-asyncio to v1.5.8
  ([`7483c99`](https://github.com/kantord/SeaGOAT/commit/7483c99540d364bb4023a5280307a2223f442853))

### Chores

- **deps**: Update dependency pyright to v1.1.327
  ([`ffcc519`](https://github.com/kantord/SeaGOAT/commit/ffcc519342fef9cffabb783b0887dc823b84c234))

### Refactoring

- Use a single file for all server info
  ([`76471bb`](https://github.com/kantord/SeaGOAT/commit/76471bb9f22245868e27c9d48bda5c0ff34677eb))


## v0.25.0 (2023-09-13)

### Features

- Include score for result lines
  ([`868d01f`](https://github.com/kantord/SeaGOAT/commit/868d01fa7f25b01255beeb1207f77327e152f632))

- Include score in results
  ([`2cde673`](https://github.com/kantord/SeaGOAT/commit/2cde67396b7e97302091883dbe8bf68169811aec))

- Make scores rounded to 4 digits
  ([`80c4ec2`](https://github.com/kantord/SeaGOAT/commit/80c4ec2b6800b09714a32480af83e7a38fef596f))


## v0.24.0 (2023-09-13)

### Features

- Make grep vs chroma results more balanced
  ([`c802358`](https://github.com/kantord/SeaGOAT/commit/c8023586ffcd92d0c0d3b74aa00e819f615ad03d))


## v0.23.6 (2023-09-13)

### Bug Fixes

- Avoid crashing when there are no results
  ([`49d28a2`](https://github.com/kantord/SeaGOAT/commit/49d28a2cd768633868199400673c70ba2095e6e6))

test: test what happens when there are no results

### Documentation

- Update macos call to action in README
  ([`ad53cad`](https://github.com/kantord/SeaGOAT/commit/ad53cad2013fb4b822c01f6183b4fcfd004b57d4))


## v0.23.5 (2023-09-12)

### Bug Fixes

- **deps**: Update dependency setuptools to v68.2.2
  ([`45c69a0`](https://github.com/kantord/SeaGOAT/commit/45c69a07de8f050c90ec981b4af16214eee20d11))


## v0.23.4 (2023-09-12)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.10
  ([`837443e`](https://github.com/kantord/SeaGOAT/commit/837443ef8c648ebc7e0736e822a564d422897f4f))

- **deps**: Update dependency gitpython to v3.1.36
  ([`48c9a18`](https://github.com/kantord/SeaGOAT/commit/48c9a181d8955fbc4de333b1797b404322edf823))


## v0.23.3 (2023-09-12)

### Bug Fixes

- Fix tests in mac os
  ([`9f215fd`](https://github.com/kantord/SeaGOAT/commit/9f215fdafa5b8ef33e8e8eaddeed70d14c70b74a))

### Continuous Integration

- Run all tests on Mac OS
  ([`68cb84a`](https://github.com/kantord/SeaGOAT/commit/68cb84a6c02d07dc667688485de43099d08f93fc))

- Run more tests for Mac OS
  ([`b3f8406`](https://github.com/kantord/SeaGOAT/commit/b3f84065210dd844536c2a843e96d6616d480b51))


## v0.23.2 (2023-09-11)

### Bug Fixes

- **deps**: Update dependency setuptools to v68.2.1
  ([`54cfc12`](https://github.com/kantord/SeaGOAT/commit/54cfc128c2fc66764724ae9f1701ea868bd10540))

### Chores

- **deps**: Update dependency black to v23.9.1
  ([`d414da7`](https://github.com/kantord/SeaGOAT/commit/d414da7d2219f6bb72d6d212f3a76495723cb366))

- **deps**: Update dependency mkdocs-material to v9.3.0
  ([`fa540bc`](https://github.com/kantord/SeaGOAT/commit/fa540bc7576e61b72bad09b35fe58045d534fdac))


## v0.23.1 (2023-09-10)

### Bug Fixes

- Use a Queue type that works on Mac OS
  ([`d6d6761`](https://github.com/kantord/SeaGOAT/commit/d6d67616aaf7012c8019477541f3b56ab971f3be))


## v0.23.0 (2023-09-10)

### Chores

- **deps**: Update dependency black to v23.9.0
  ([`8b82efc`](https://github.com/kantord/SeaGOAT/commit/8b82efc3dcafa16c5471e6fcf6bc50fa2f111d9a))

### Documentation

- Add info about system requirements
  ([`4cf71fa`](https://github.com/kantord/SeaGOAT/commit/4cf71faeb8738e1a01a48bc2560a2628c83da585))

- Add titles to slideshow gif
  ([`c581e36`](https://github.com/kantord/SeaGOAT/commit/c581e3660938c9f9bbb0654a0b039f891f73208b))

- Change gif theme
  ([`a9b76ad`](https://github.com/kantord/SeaGOAT/commit/a9b76adc4c21418fbf5709ae9440d71841412af6))

- Improve gif quality
  ([`3c7a96a`](https://github.com/kantord/SeaGOAT/commit/3c7a96abcfa57aee14dcbd1c32b665622c98b677))

.

docs: update asciinema cast

docs: update dmoe gif

- Use a slideshow for the demo gif
  ([`0e8c510`](https://github.com/kantord/SeaGOAT/commit/0e8c5107e098c676915b153305ef8bc91e772cb3))

### Features

- Use waitress as an HTTP server
  ([`16b31c2`](https://github.com/kantord/SeaGOAT/commit/16b31c244056d29d6d90d5e6c6b4348c53cffe9e))


## v0.22.1 (2023-09-08)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.7
  ([`43b963c`](https://github.com/kantord/SeaGOAT/commit/43b963c98fd5c5d24a5571c4abfea4948bbc4185))


## v0.22.0 (2023-09-08)

### Documentation

- Fix too long lines in SECURITY.md
  ([`73c8d0b`](https://github.com/kantord/SeaGOAT/commit/73c8d0b3977c0ecd9459b32014215d2ad24f206a))

### Features

- Make regular expressions case insensitive
  ([`868c5f5`](https://github.com/kantord/SeaGOAT/commit/868c5f528b4f1f5cfbbdd047d5bd823a3d97b9db))


## v0.21.0 (2023-09-08)

### Features

- Automatically update database if codebase changes
  ([`1218f2c`](https://github.com/kantord/SeaGOAT/commit/1218f2c5bf929349198493fefae1ca5d3343f7d3))


## v0.20.2 (2023-09-08)

### Bug Fixes

- **deps**: Update dependency orjson to v3.9.6
  ([`7dd57be`](https://github.com/kantord/SeaGOAT/commit/7dd57be96b3bedcbf1185af9c8d6e694a7a50a2b))

### Chores

- **deps**: Update dependency pytest to v7.4.2
  ([`499c433`](https://github.com/kantord/SeaGOAT/commit/499c433fbc006d47ea478b710328cef4ab57e9e3))


## v0.20.1 (2023-09-07)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.35
  ([`282cba4`](https://github.com/kantord/SeaGOAT/commit/282cba4e95fbf4cc5a276265fc51b0c3b90ba10f))

### Chores

- **deps**: Update dependency pyright to v1.1.326
  ([`2d3ec94`](https://github.com/kantord/SeaGOAT/commit/2d3ec94476a340821d9cd04dbc488c36f6c6ba7a))

### Continuous Integration

- Enable testing for mac os
  ([`6033e9e`](https://github.com/kantord/SeaGOAT/commit/6033e9ea7c7fca95ee716d58db39f68fce053e63))

- Enable testing for windows
  ([`1edae8e`](https://github.com/kantord/SeaGOAT/commit/1edae8e4b9272906300046cf99bb5de8fd4256aa))

### Documentation

- Add faq section
  ([`e02bb1b`](https://github.com/kantord/SeaGOAT/commit/e02bb1badeca0b2289dc6e6ac045f2d7edf97c9f))

- Update project description in readme
  ([`d0a268a`](https://github.com/kantord/SeaGOAT/commit/d0a268a388299a0bedba86971f58740154489c68))


## v0.20.0 (2023-09-07)

### Features

- Show a warning when SeaGOAT is outdated
  ([`6c64239`](https://github.com/kantord/SeaGOAT/commit/6c6423926a49ea343e7d45faad9a5beb51174607))

fixes #171


## v0.19.5 (2023-09-07)

### Bug Fixes

- **deps**: Update dependency setuptools to v68.2.0
  ([`2925223`](https://github.com/kantord/SeaGOAT/commit/292522369e14c0cd658fa31c01bbd5ae62eabdc3))


## v0.19.4 (2023-09-06)

### Performance Improvements

- Avoid wasting time processing irrelevant results
  ([`b03b936`](https://github.com/kantord/SeaGOAT/commit/b03b9364550977c70dd88241ba41b3217994069a))


## v0.19.3 (2023-09-06)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.9
  ([`9ec0b6a`](https://github.com/kantord/SeaGOAT/commit/9ec0b6acf6af29d7caffa0a141815e5fc8eae2a6))

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.8
  ([`2f23318`](https://github.com/kantord/SeaGOAT/commit/2f233184f64692d632968ac183b88532f2bd3a25))

### Refactoring

- Add address to get_server_info
  ([`e8e33b6`](https://github.com/kantord/SeaGOAT/commit/e8e33b6d706c21c17f990e3f57e4cb885bcfdbe1))

- Create get_server_info()
  ([`963a6d5`](https://github.com/kantord/SeaGOAT/commit/963a6d573a73d682c643ae93a4958b1a248abc44))

- Extract get_json_file_contents
  ([`48264b9`](https://github.com/kantord/SeaGOAT/commit/48264b906093cd18862d20d7f47639bca46db642))

- Move get_free_port to utils
  ([`9caefa9`](https://github.com/kantord/SeaGOAT/commit/9caefa9170d81144f38cc6fe1e9c74b80c351915))

- Move is_server_running to utils
  ([`a9004c9`](https://github.com/kantord/SeaGOAT/commit/a9004c9a6eaca8c497216d78cc9865c461cd6a0f))

- Remove load_server_info
  ([`be71e62`](https://github.com/kantord/SeaGOAT/commit/be71e6269012097775f69012f43b3d8bb0d25938))

- Simplify args of is_server_running()
  ([`f9c2b4b`](https://github.com/kantord/SeaGOAT/commit/f9c2b4b6041083448219c45ce25c24562df5353c))

- Simplify load_server_info
  ([`ec6e501`](https://github.com/kantord/SeaGOAT/commit/ec6e5015456b6e3e217b87bfcfdd0798f43e8518))

- Use orjson in utils
  ([`6bd61e4`](https://github.com/kantord/SeaGOAT/commit/6bd61e4e9883cbbd0db6868e9474ff6978d5f7ee))


## v0.19.2 (2023-09-04)

### Chores

- **deps**: Update actions/checkout action to v4
  ([`56934cb`](https://github.com/kantord/SeaGOAT/commit/56934cb2da053cd59deb0da038060cf8b3bd4013))

- **deps**: Update dependency mkdocs-material to v9.2.7
  ([`ead0117`](https://github.com/kantord/SeaGOAT/commit/ead01173b2f0620c7e33a754e87a074b04923fd5))

- **deps**: Update dependency pre-commit to v3.4.0
  ([`0dfd947`](https://github.com/kantord/SeaGOAT/commit/0dfd9473dc7f53055e669c9920dbcbc0449e2e11))

- **deps**: Update dependency pytest to v7.4.1
  ([`8479a16`](https://github.com/kantord/SeaGOAT/commit/8479a1673a78bfbc1860c151653e652eabbeda8f))

### Performance Improvements

- Avoid double deserlization
  ([`6e1ecc4`](https://github.com/kantord/SeaGOAT/commit/6e1ecc40bec81ba211959707ecc176f5c658d932))

- Avoid double serialization
  ([`981532a`](https://github.com/kantord/SeaGOAT/commit/981532af82541768b891f29b5a9423ffab3910f0))

- Avoid overfetching results
  ([`c0c1c6c`](https://github.com/kantord/SeaGOAT/commit/c0c1c6c494a48bab71a8ac5ca871b22180fe71c0))

- Remove redundant code
  ([`8752892`](https://github.com/kantord/SeaGOAT/commit/87528920fe11e1cfda5cbfdf42503a847055759a))

- Use a faster json deserialization tool
  ([`090e8d5`](https://github.com/kantord/SeaGOAT/commit/090e8d5e106487635638a8651fc37386b0770064))

- Use a faster JSON serialization tool
  ([`3187315`](https://github.com/kantord/SeaGOAT/commit/31873152ae936f6925f8569f18026b6aea2d9250))


## v0.19.1 (2023-09-02)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.34
  ([`0548a84`](https://github.com/kantord/SeaGOAT/commit/0548a84d96e06e9202014b6f82a07e951c7abc6e))

### Chores

- Log when a task on the queue is being handled
  ([`55321ba`](https://github.com/kantord/SeaGOAT/commit/55321ba252da05f0fe833ba9fcfb8217231b8630))

- **deps**: Update dependency syrupy to v4.5.0
  ([`d1d6700`](https://github.com/kantord/SeaGOAT/commit/d1d670016853708eaec7d5c86035d9323f3b02ad))


## v0.19.0 (2023-09-01)

### Bug Fixes

- Never use pager in bat
  ([`86e8d5d`](https://github.com/kantord/SeaGOAT/commit/86e8d5d8697d3999690e475969ec27a5fd255551))

### Chores

- **deps**: Update dependency ipython to v8.15.0
  ([`9c19d36`](https://github.com/kantord/SeaGOAT/commit/9c19d367355cea2f17f7c4e22cc1820570638be8))

### Documentation

- Document bat usage
  ([`173853c`](https://github.com/kantord/SeaGOAT/commit/173853cd93463e1c436e96357442a0a5a93b7437))

### Features

- Display results with bat
  ([`199b06d`](https://github.com/kantord/SeaGOAT/commit/199b06daa293875da8d192cf97bf54c3861255bb))

fixes: #145

- Group results together when printing with bat
  ([`f8e26f8`](https://github.com/kantord/SeaGOAT/commit/f8e26f8dd7a58becccd494a2f48b8fa04993364f))

### Refactoring

- Extract print_result_block()
  ([`3acbe18`](https://github.com/kantord/SeaGOAT/commit/3acbe18bcd50bd1d37df42aa871512d5ceed6b8e))

- Iterate lines in display_results()
  ([`ebadc81`](https://github.com/kantord/SeaGOAT/commit/ebadc8157685bd271210c376d940cac6f9b4a349))


## v0.18.0 (2023-09-01)

### Features

- Only display full code blocks in result
  ([`e2767f9`](https://github.com/kantord/SeaGOAT/commit/e2767f98ece3023e01ec4a6d95cd14701b11f842))

### Refactoring

- Count line types for each block
  ([`aa13645`](https://github.com/kantord/SeaGOAT/commit/aa1364569541205696930663ae34543ea5353dcc))


## v0.17.2 (2023-09-01)

### Bug Fixes

- **deps**: Update dependency gitpython to v3.1.33
  ([`7e25ab5`](https://github.com/kantord/SeaGOAT/commit/7e25ab52bfe3b2d4c95126fac25ba82250b92011))

### Refactoring

- Add to_json() to ResultBlock
  ([`a1423be`](https://github.com/kantord/SeaGOAT/commit/a1423be803e6892ac0a362f058e7a3dfb07d3cec))

- Create ResultBlock
  ([`f02fdcd`](https://github.com/kantord/SeaGOAT/commit/f02fdcdeeffc2406a2a18ad0d918fa93a4d4e22b))

- Create utils folder
  ([`6244c51`](https://github.com/kantord/SeaGOAT/commit/6244c51de8a27e83f4ee152375150d6da1386214))

- Extract _get_context
  ([`2d8c24a`](https://github.com/kantord/SeaGOAT/commit/2d8c24a6c3df2aa3cad4aa21949a36f94cbfa050))

- Extract _handle_task
  ([`68fe9d8`](https://github.com/kantord/SeaGOAT/commit/68fe9d86d1129c7701add050ffd290b1e5155fe8))

- Extract BaseQueue
  ([`73edaf2`](https://github.com/kantord/SeaGOAT/commit/73edaf281860bfd7349d2fce1f08c01acc156829))

- Extract display utils to a separate files
  ([`9efef1b`](https://github.com/kantord/SeaGOAT/commit/9efef1bef098564e0ccff1ee4fea628306f9733c))

- Force kwargs only for queues
  ([`2127263`](https://github.com/kantord/SeaGOAT/commit/21272634d777cb819c713ae3ecc4f6d7ad7c4319))

- Group continuous lines into blocks
  ([`6a15673`](https://github.com/kantord/SeaGOAT/commit/6a15673e27bf906f8aca4e7eb000a8e24ba56acf))

- Handle chunks using task handlers
  ([`9489715`](https://github.com/kantord/SeaGOAT/commit/9489715105999bfdd428dccf0f6caa722e75c191))

- Move queue to a separate folder
  ([`438887d`](https://github.com/kantord/SeaGOAT/commit/438887d22569c0e59cf6353893881227a2cd04ee))

- Move wait_for to utils
  ([`1bb1255`](https://github.com/kantord/SeaGOAT/commit/1bb12558c5e24d0b1302a59de1f8ae06e05639de))

- Move worker function to BaseQueue
  ([`0ff8be2`](https://github.com/kantord/SeaGOAT/commit/0ff8be2bffbcf9339c58f603b41d8f8dcecc7b1e))

- Nest lines under blocks
  ([`b50158f`](https://github.com/kantord/SeaGOAT/commit/b50158f0e6181f3f6721c321475112dfef512542))

- Rename "lines" to "blocks"
  ([`27321fc`](https://github.com/kantord/SeaGOAT/commit/27321fc7579690a67dcebe43756d5e994dd95081))

- Rename chunks_to_analyze to low_priority_queue
  ([`440e9da`](https://github.com/kantord/SeaGOAT/commit/440e9daa27c7fa1324abaa1fe8217c649726e1ad))

- Rename enqueue to enqueue_high_prio
  ([`221dba8`](https://github.com/kantord/SeaGOAT/commit/221dba8317b6fa0dbd42ade79ec46b067ba7c138))

- Reuse _handle_task
  ([`cdfca1e`](https://github.com/kantord/SeaGOAT/commit/cdfca1ea8e1bfc0c4529282bbb15a49dbbd81a81))

- Use Task dataclass instead of named tuple
  ([`ba81343`](https://github.com/kantord/SeaGOAT/commit/ba813431b229e1b6aac4880120a23f5afdfe6e3b))

- Use Task for low prio queues
  ([`b61bc29`](https://github.com/kantord/SeaGOAT/commit/b61bc292ed2f6d868def8ae9d272cf195ead66b7))

### Testing

- Fix flaky test
  ([`528e639`](https://github.com/kantord/SeaGOAT/commit/528e63979fc60622846a643c6fc8ee8a2c8373ac))


## v0.17.1 (2023-08-31)

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.6
  ([`e210648`](https://github.com/kantord/SeaGOAT/commit/e2106485b8fe9453ef55d595bef2f0a7b6393cf2))

- **deps**: Update dependency pyright to v1.1.325
  ([`018c1f6`](https://github.com/kantord/SeaGOAT/commit/018c1f6371845bc10e262f93085a15464b76c35a))

### Performance Improvements

- Avoid importing pygments when it's not needed
  ([`25fb7ac`](https://github.com/kantord/SeaGOAT/commit/25fb7acba2803d38c88b5ae19978fd4040125bcc))

- Avoid loading server dependencies in CLI
  ([`e26078d`](https://github.com/kantord/SeaGOAT/commit/e26078db97e4b14c459f5655c93e4d6bd0f78e8e))

fixes #126


## v0.17.0 (2023-08-30)

### Chores

- **deps**: Update dependency syrupy to v4.4.0
  ([`396c6f6`](https://github.com/kantord/SeaGOAT/commit/396c6f6239c8b8b50ff60ecbdf8157181fb4457a))

### Features

- Allow starting server before preanalyzing chunks
  ([`e28ffd8`](https://github.com/kantord/SeaGOAT/commit/e28ffd88ae93dad5a5e85a21ecec024175ad6b0f))

- Analyze all files using the queue
  ([`84ea9f4`](https://github.com/kantord/SeaGOAT/commit/84ea9f4eadc724529fe0cf3ba19a57f90f833cfe))

- Disable telemetry for chromadb
  ([`dfcf053`](https://github.com/kantord/SeaGOAT/commit/dfcf05313c03652ab318819e330b2053363b57ba))

- Display a warning if chunks are not fully analyzed
  ([`6bc200d`](https://github.com/kantord/SeaGOAT/commit/6bc200d2dd7a0065d403fda281da28e002507a05))

- Estimate accuracy using square root formula
  ([`d31c13d`](https://github.com/kantord/SeaGOAT/commit/d31c13da0430894b7d90ad4cd5713b4eff84fbb6))

- Use a more sophisticated formula for accuracy
  ([`c3fa172`](https://github.com/kantord/SeaGOAT/commit/c3fa1723b0ef3307ead73c615014408c79be50e3))


## v0.16.2 (2023-08-29)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.8
  ([`cb93d6e`](https://github.com/kantord/SeaGOAT/commit/cb93d6ec9e7582e3d36360bcde3c9d8574aad629))

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.4
  ([`4f47410`](https://github.com/kantord/SeaGOAT/commit/4f47410307e4de55ba8bd01800ef8af27c2edade))

- **deps**: Update dependency mkdocs-material to v9.2.5
  ([`59e6ac7`](https://github.com/kantord/SeaGOAT/commit/59e6ac73dff76d68ab8bcce854a246df2fee1803))

- **deps**: Update dependency python-semantic-release to v8.0.8
  ([`95510e9`](https://github.com/kantord/SeaGOAT/commit/95510e95366a6335e103163b730f8e9aa91fb1d4))

- **deps**: Update dependency syrupy to v4.3.0
  ([`650d4e1`](https://github.com/kantord/SeaGOAT/commit/650d4e14119c1d5e784a04e8e39da01321271cce))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.8
  ([`2b9512b`](https://github.com/kantord/SeaGOAT/commit/2b9512b475d1d7ed7b1af7a8190a58e12ab58964))


## v0.16.1 (2023-08-24)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.7
  ([`e03deb4`](https://github.com/kantord/SeaGOAT/commit/e03deb40748c4c486c5392f4b0cdce1ce3b24b47))

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.3
  ([`4eeecea`](https://github.com/kantord/SeaGOAT/commit/4eeeceaa329eecb9b507e42fa774bf29f1971296))

- **deps**: Update dependency pyright to v1.1.324
  ([`5c3bba0`](https://github.com/kantord/SeaGOAT/commit/5c3bba08aac47b040d4b0efd1fcfa38900091f38))

### Documentation

- Add "bat-signal"
  ([`91f35ad`](https://github.com/kantord/SeaGOAT/commit/91f35adecb3f5e37354404b2b4a6d8ac4e85e8f3))

part of this documentation:
  https://app.gitbook.com/o/frj4DkAraQA62Kx3r3Ah/s/aGFK5cc3nFU7yY7QWW6r/builders-area/guides/week-1-kick-ass-readme-+-intro

- Fix formatting issue
  ([`f98c440`](https://github.com/kantord/SeaGOAT/commit/f98c440f85b02ac00a256ddb47b2917f1550e759))


## v0.16.0 (2023-08-22)

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.2
  ([`c7c37bb`](https://github.com/kantord/SeaGOAT/commit/c7c37bba6c7788024e736b273b619585e3650664))

### Features

- Allow analyzing a specific number of files in Engine
  ([`7d7cb66`](https://github.com/kantord/SeaGOAT/commit/7d7cb66751faeed676909f788e3736cfdd6ef1df))

### Refactoring

- Extract _process_chunk
  ([`4392727`](https://github.com/kantord/SeaGOAT/commit/4392727ad8017255c18c342ea28f84e37e7455d8))

### Testing

- Make source faker reusable
  ([`e25ecb7`](https://github.com/kantord/SeaGOAT/commit/e25ecb74e50c7691358671e6cf29950ed5f7d105))


## v0.15.2 (2023-08-22)

### Bug Fixes

- Task queue unexpectedly dies
  ([`b217b6a`](https://github.com/kantord/SeaGOAT/commit/b217b6acdd25edd57eeecc23bd57ca291a1600bb))


## v0.15.1 (2023-08-22)

### Bug Fixes

- **deps**: Update dependency flask to v2.3.3
  ([`06b9157`](https://github.com/kantord/SeaGOAT/commit/06b9157fa7f49dad2ffdb5d9bb999a44e7838d81))

### Chores

- **deps**: Update dependency mkdocs-material to v9.2.0
  ([`75edfd3`](https://github.com/kantord/SeaGOAT/commit/75edfd361ef19aa76824e608e065553b5e2437da))

- **deps**: Update dependency mkdocs-material to v9.2.1
  ([`28a8066`](https://github.com/kantord/SeaGOAT/commit/28a8066f12fb6acfbcdc91d5d4c257352b370fca))

- **deps**: Update dependency syrupy to v4.2.1
  ([`c535201`](https://github.com/kantord/SeaGOAT/commit/c53520176fe5a2e6a04e77dd11f84db9ddf00ec5))


## v0.15.0 (2023-08-21)

### Chores

- **deps**: Update dependency syrupy to v4.2.0
  ([`984697e`](https://github.com/kantord/SeaGOAT/commit/984697e6083a3c029fa3a85a8c9958b63a1b6b55))

### Features

- Allow running server on custom port
  ([`01f36d9`](https://github.com/kantord/SeaGOAT/commit/01f36d92e39859c6dffceea78903c382ab1da595))

fixes #75

### Refactoring

- Create a simple task queue
  ([`4cb0017`](https://github.com/kantord/SeaGOAT/commit/4cb0017ef5f64f9b84ca7af3cdfc64bc609b8141))

- Extract get_free_port()
  ([`1dfcaa3`](https://github.com/kantord/SeaGOAT/commit/1dfcaa3717cd44908f848cba62e4c47f267892ad))


## v0.14.0 (2023-08-19)

### Bug Fixes

- Display server errors to user
  ([`d768d6f`](https://github.com/kantord/SeaGOAT/commit/d768d6f9ba67f840616a7ecfcf82b956dc7ee634))

fixes #114

### Features

- Add --version to seagoat-server
  ([`8c2e127`](https://github.com/kantord/SeaGOAT/commit/8c2e127079e1db5548839c47a8214fc205ae4adf))

fixes #101

### Refactoring

- Use click.echo() instead of print()
  ([`d147008`](https://github.com/kantord/SeaGOAT/commit/d14700844027f53cb203a7a0f7e6f62703bea6ec))


## v0.13.0 (2023-08-18)

### Features

- Add --context/--context-above-/--context-below
  ([`4fe4887`](https://github.com/kantord/SeaGOAT/commit/4fe4887e9dbb9c355ae664e30906b7dc21dcdbe0))

refactor: extract _include_context_lines


## v0.12.5 (2023-08-18)

### Bug Fixes

- **deps**: Update dependency setuptools to v68.1.2
  ([`dcf57e6`](https://github.com/kantord/SeaGOAT/commit/dcf57e65e5c8f794267dd9f9ff1d1d665ba7fb3a))

### Chores

- **deps**: Update dependency syrupy to v4.1.1
  ([`bc55692`](https://github.com/kantord/SeaGOAT/commit/bc55692870c1a4f959b78ba841f9d6781e9caf0c))


## v0.12.4 (2023-08-17)

### Bug Fixes

- **deps**: Update dependency click to v8.1.7
  ([`e8f0de1`](https://github.com/kantord/SeaGOAT/commit/e8f0de146bfb33314318e1e38416e5254dccb77b))

### Chores

- **deps**: Update dependency pyright to v1.1.323
  ([`2811f26`](https://github.com/kantord/SeaGOAT/commit/2811f265df0fc2539da250690b1f218ced3fdd14))

- **deps**: Update dependency python-semantic-release to v8.0.7
  ([`2b0a79e`](https://github.com/kantord/SeaGOAT/commit/2b0a79e4a1b7ad588bf1a50a4e088fa756c58a80))

- **deps**: Update dependency syrupy to v4.1.0
  ([`63e5e84`](https://github.com/kantord/SeaGOAT/commit/63e5e844865c24c7edfa642a2f7b9412aae7e1c5))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.7
  ([`237fd96`](https://github.com/kantord/SeaGOAT/commit/237fd96b8d9045d3684c1f9ca3377f941c262a7d))


## v0.12.3 (2023-08-15)

### Bug Fixes

- **deps**: Update dependency setuptools to v68.1.0
  ([`a445ae4`](https://github.com/kantord/SeaGOAT/commit/a445ae454e3d4437fcdd00214ff02d70f8c4e4b0))


## v0.12.2 (2023-08-15)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.6
  ([`e1520c8`](https://github.com/kantord/SeaGOAT/commit/e1520c8e70d488f6cddd3f63d7608ddf07b222d4))

### Chores

- **deps**: Update dependency exceptiongroup to v1.1.3
  ([`01c03ca`](https://github.com/kantord/SeaGOAT/commit/01c03caad9f455cc3aa542dbeb418575689246e4))

- **deps**: Update dependency python-semantic-release to v8.0.6
  ([`a1b3fd9`](https://github.com/kantord/SeaGOAT/commit/a1b3fd9daf825d9392c2635b0743d368292f8dec))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.6
  ([`b8d4f04`](https://github.com/kantord/SeaGOAT/commit/b8d4f04ee982c874e86b0b97ba80ca57ae9e8bf7))


## v0.12.1 (2023-08-12)

### Chores

- **deps**: Update dependency pyright to v1.1.322
  ([`c3c053f`](https://github.com/kantord/SeaGOAT/commit/c3c053f88424d78156fe86be56785dc885a1551b))

### Performance Improvements

- Dramatically speed up frecency analysis
  ([`84e8345`](https://github.com/kantord/SeaGOAT/commit/84e8345e1d00c03696103da5083b1d550d06aa15))


## v0.12.0 (2023-08-12)

### Chores

- **deps**: Update dependency python-semantic-release to v8.0.5
  ([`091d0b0`](https://github.com/kantord/SeaGOAT/commit/091d0b029cc2d136341146828866d9f191b54dd2))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.5
  ([`ccd05f9`](https://github.com/kantord/SeaGOAT/commit/ccd05f9495ed72892fb7fbb0b7239b92fcdbc04b))

### Features

- Reduce bias/noise in result sorting
  ([`557ae30`](https://github.com/kantord/SeaGOAT/commit/557ae309c85fe7b627aabc108e83ee96680ef182))


## v0.11.0 (2023-08-10)

### Features

- Include reason why line was included in result
  ([`8df8101`](https://github.com/kantord/SeaGOAT/commit/8df8101cead6cf4c51680eefaa25d6be560816af))

### Refactoring

- Use dict instead of set to store result lines
  ([`8d26fda`](https://github.com/kantord/SeaGOAT/commit/8d26fda489b757e00726c6944d927f217f5fdb62))


## v0.10.6 (2023-08-10)

### Bug Fixes

- **deps**: Update dependency tqdm to v4.66.1
  ([`b29ba3b`](https://github.com/kantord/SeaGOAT/commit/b29ba3b277b8ddee9f44e8ed22e1df85faa45399))

### Chores

- **deps**: Update dependency pyright to v1.1.321
  ([`5d7fe81`](https://github.com/kantord/SeaGOAT/commit/5d7fe81937e59d96c9def07ce7b80103d530bf48))


## v0.10.5 (2023-08-09)

### Code Style

- Remove unnecessary pylint ignore
  ([`56ebcdd`](https://github.com/kantord/SeaGOAT/commit/56ebcdd1cb56be044068934317c23de909cbbc8c))

### Performance Improvements

- Forward limit clue to server
  ([`dacb96d`](https://github.com/kantord/SeaGOAT/commit/dacb96d3def75602abec1f1ec5bb904819012599))

- Limit number of regex results per file
  ([`13bec2a`](https://github.com/kantord/SeaGOAT/commit/13bec2a015a17b8bfa2d0b46be4b5462b5756d96))

- Limit regexp file size to 200K
  ([`9cc2c5f`](https://github.com/kantord/SeaGOAT/commit/9cc2c5fdefd45df9e4cba27d8ae22fa538e12ce8))


## v0.10.4 (2023-08-09)

### Bug Fixes

- **deps**: Update dependency tqdm to v4.66.0
  ([`ec737ca`](https://github.com/kantord/SeaGOAT/commit/ec737ca9238acd2af90605d226d15ffc70eb7e73))


## v0.10.3 (2023-08-09)

### Bug Fixes

- **deps**: Update dependency tqdm to v4.65.2
  ([`1e09ac9`](https://github.com/kantord/SeaGOAT/commit/1e09ac9064231ef44614035754e6e976f017784b))


## v0.10.2 (2023-08-08)

### Bug Fixes

- **deps**: Update dependency tqdm to v4.65.1
  ([`900c61e`](https://github.com/kantord/SeaGOAT/commit/900c61ee627eaefb7fee943a5a8c3c98d77eae18))


## v0.10.1 (2023-08-08)

### Performance Improvements

- Avoid overfetching data when limit is specified
  ([`a7904cf`](https://github.com/kantord/SeaGOAT/commit/a7904cfeca639fc4b04bc1daf9d528a74ef3eef2))


## v0.10.0 (2023-08-07)

### Bug Fixes

- Re-add missing CLI documentation
  ([`1955e2f`](https://github.com/kantord/SeaGOAT/commit/1955e2fe7eac24a6ea0ed4991ccad910cb2a97f6))

### Documentation

- Document how to use regular expressions
  ([`0bce61b`](https://github.com/kantord/SeaGOAT/commit/0bce61b723aa32c524d656ab1d8ca72f3fbb9a2e))

### Features

- Allow combining regexp and vector embeddings
  ([`1a7c40c`](https://github.com/kantord/SeaGOAT/commit/1a7c40cd2f4d9fcdc21ad1b6b5976873d358318e))

### Testing

- Add a unit test for the ripgrep source
  ([`444b7ba`](https://github.com/kantord/SeaGOAT/commit/444b7ba98f1297587af0cf87643c2ef6db78aa4e))

- Add missing docs for regexp
  ([`91f2873`](https://github.com/kantord/SeaGOAT/commit/91f2873a4c1970ad42ddae79133b496f4eb66a5f))


## v0.9.3 (2023-08-06)

### Bug Fixes

- **deps**: Update dependency pygments to v2.16.1
  ([`262484a`](https://github.com/kantord/SeaGOAT/commit/262484ad7ea4096691220cc340ef06277814a3c5))


## v0.9.2 (2023-08-04)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.5
  ([`36e7001`](https://github.com/kantord/SeaGOAT/commit/36e7001bf3c82d615eafc00ce815c05b41649e65))

### Documentation

- Add demo gif
  ([`3efad89`](https://github.com/kantord/SeaGOAT/commit/3efad89055c5676180589bd6dcd4838fd75bebb5))

- Group patch versions together to avoid spamming
  ([`f3c41cc`](https://github.com/kantord/SeaGOAT/commit/f3c41ccf63545e37394af987d728ec41e0e29972))


## v0.9.1 (2023-08-02)

### Bug Fixes

- **deps**: Update dependency chromadb to v0.4.4
  ([`88df96c`](https://github.com/kantord/SeaGOAT/commit/88df96c70c6bebc6b5f073d1d115a354e4d22da6))

### Chores

- Add python-semantic-release as a dependency
  ([`b426e55`](https://github.com/kantord/SeaGOAT/commit/b426e55ca45d50e7428b79fcf84c88cb3f3635e4))

### Documentation

- Add title to code examples to save space
  ([`4febf4f`](https://github.com/kantord/SeaGOAT/commit/4febf4f49b30dd486d268e8cfa9f2b20b8081a19))

- Allow copying code examples
  ([`88f1891`](https://github.com/kantord/SeaGOAT/commit/88f1891bdd8ba4b37c790591829297e4fb857c70))

- Document that SeaGOAT only works with Git
  ([`f90bb2e`](https://github.com/kantord/SeaGOAT/commit/f90bb2e29a8a37829ef8c0f9893d3ceba669cbe9))

- Document usage
  ([`7e0445c`](https://github.com/kantord/SeaGOAT/commit/7e0445c8ff7e4a44a6d41e4e880168b6609abf5f))

- Put usage examples close to relevant sections
  ([`12f6282`](https://github.com/kantord/SeaGOAT/commit/12f6282510f41140bee8456d87514a9d99601716))

- Use syntax highlight configuration from docs
  ([`f900aa6`](https://github.com/kantord/SeaGOAT/commit/f900aa6fbe61544f3ac0301b15ded4bb539347e1))

https://squidfunk.github.io/mkdocs-material/reference/code-blocks/#configuration


## v0.9.0 (2023-08-02)

### Chores

- **deps**: Update dependency pyright to v1.1.320
  ([`3ac3b81`](https://github.com/kantord/SeaGOAT/commit/3ac3b811c940b89c92147356cecb901c2aca161d))

### Continuous Integration

- Update docs build to use semantic-release to get the version
  ([`1f602e8`](https://github.com/kantord/SeaGOAT/commit/1f602e87dfa03567ee09d01736e88616b2f340a3))

### Documentation

- Recommend using pipx instead of pip
  ([`4afe920`](https://github.com/kantord/SeaGOAT/commit/4afe9202a7d18e3979f56caf6b2a057743d60061))

### Features

- Allow limiting the number of results
  ([`99a1d7b`](https://github.com/kantord/SeaGOAT/commit/99a1d7be02c2013044aff7ea3547ac0668a6e498))

- Allow short format for --max-results
  ([`2817be7`](https://github.com/kantord/SeaGOAT/commit/2817be75434a5d010b306b5bee6a177b3c713394))

### Refactoring

- Use an iterator for limiting the results
  ([`6d92543`](https://github.com/kantord/SeaGOAT/commit/6d925433778a2986b07be3ff58bd8a937c90d555))


## v0.8.9 (2023-07-31)

### Bug Fixes

- Enable docs deployment again
  ([`1efbaa0`](https://github.com/kantord/SeaGOAT/commit/1efbaa0858d4682c9830f6b857f0e53dba030cde))


## v0.8.8 (2023-07-30)

### Bug Fixes

- Fix git identity for deployments
  ([`7ed0350`](https://github.com/kantord/SeaGOAT/commit/7ed0350be77b25141c731d879f8e0b2ddac386e8))


## v0.8.7 (2023-07-30)

### Bug Fixes

- Temporarily remove docs deployment
  ([`038c6cd`](https://github.com/kantord/SeaGOAT/commit/038c6cd244d184b31f26b5c1234d8468ecb0cf9f))

### Continuous Integration

- Automatically create latest tag
  ([`26a0181`](https://github.com/kantord/SeaGOAT/commit/26a0181e4fedfee11bac41cd24b02745aa04e394))


## v0.8.6 (2023-07-30)

### Bug Fixes

- Fix poetry install in docs build
  ([`0cc4620`](https://github.com/kantord/SeaGOAT/commit/0cc4620e7d9e68ecead4a585b67c77c8347ba9d5))


## v0.8.5 (2023-07-30)

### Bug Fixes

- Try to fix docs build
  ([`b03bf35`](https://github.com/kantord/SeaGOAT/commit/b03bf35086b45e5bcbc3bd2c3de467a4be92c120))


## v0.8.4 (2023-07-30)

### Bug Fixes

- Attempt to fix docs build
  ([`d3be803`](https://github.com/kantord/SeaGOAT/commit/d3be803999d02e9c7886ee0afe18d13ea1ab5943))


## v0.8.3 (2023-07-30)

### Bug Fixes

- Yet another attempt to fix docs build
  ([`35682d1`](https://github.com/kantord/SeaGOAT/commit/35682d1bafe480668e69d010d1f38c0824e054a3))


## v0.8.2 (2023-07-30)

### Bug Fixes

- Fix docs deployment after release
  ([`eafb3fa`](https://github.com/kantord/SeaGOAT/commit/eafb3fa72ad733ec8eaaceabc73cfdf9019569a7))


## v0.8.1 (2023-07-30)

### Bug Fixes

- Fix release process
  ([`ce26f81`](https://github.com/kantord/SeaGOAT/commit/ce26f811907599474d0f3494795d11b4ac5d4f7b))


## v0.8.0 (2023-07-30)

### Continuous Integration

- Fix how poetry is installed in release.yml
  ([`4c0cda2`](https://github.com/kantord/SeaGOAT/commit/4c0cda2979460870b1ccdeb2d05f0ba9fd9130dc))

- Install poetry directly before running mike
  ([`b14828e`](https://github.com/kantord/SeaGOAT/commit/b14828ea01dc95d8718ecfb6d6228f4a5a440e98))

### Documentation

- Warn user that their documentation version is outdated
  ([`5749273`](https://github.com/kantord/SeaGOAT/commit/5749273fe52376ba97db22a6b1f508230e29cea3))

### Features

- Show a more helpful message when server offline
  ([`32b9f6d`](https://github.com/kantord/SeaGOAT/commit/32b9f6d8940c7f630df12ddccbfda2942f5fdb21))


## v0.7.3 (2023-07-30)

### Bug Fixes

- **deps**: Update dependency chromadb to ^0.4.0
  ([`bebf58e`](https://github.com/kantord/SeaGOAT/commit/bebf58eb7de945da2b070ff129072f3eafbe8708))

### Continuous Integration

- Set up docs versioning
  ([`101e733`](https://github.com/kantord/SeaGOAT/commit/101e733f64cb206a8c01bb273ea4aee1399d62c6))

### Refactoring

- Remove unnecessary persist() logic
  ([`112138e`](https://github.com/kantord/SeaGOAT/commit/112138ef66924848c5b8977903afc3c58edd8eaf))


## v0.7.2 (2023-07-30)

### Bug Fixes

- Fix single-sourced version
  ([`2a97445`](https://github.com/kantord/SeaGOAT/commit/2a974452e0f5fa68bdd407018a6e7de00bd80b25))


## v0.7.1 (2023-07-30)

### Bug Fixes

- Incorrect version number is displayed with --version
  ([`3e3d553`](https://github.com/kantord/SeaGOAT/commit/3e3d553eb4da332104d1aa319470f71f1a718bb0))


## v0.7.0 (2023-07-29)

### Continuous Integration

- Automatically update AUR package
  ([`15b7ab2`](https://github.com/kantord/SeaGOAT/commit/15b7ab2fdd5d1d94537244a939c141bf70db4f2a))

- Only release aur package when new version is released
  ([`0d7d26a`](https://github.com/kantord/SeaGOAT/commit/0d7d26ac213202e6c6a2ffa92805ec75956c7356))

### Features

- Document server usage in help text
  ([`f96ac47`](https://github.com/kantord/SeaGOAT/commit/f96ac470f68a27e5769cace3d3a24dad64b7abc4))


## v0.6.1 (2023-07-28)

### Bug Fixes

- **deps**: Update dependency chromadb to ^0.4.0
  ([`5f230cc`](https://github.com/kantord/SeaGOAT/commit/5f230cc388085ea248421630a4cd826a3bfb699b))


## v0.6.0 (2023-07-28)

### Continuous Integration

- Deploy docs using poetry
  ([`027f570`](https://github.com/kantord/SeaGOAT/commit/027f570c23e56299dd286ff20061547170cc6ddd))

- Fix docs deployment
  ([`c08ea52`](https://github.com/kantord/SeaGOAT/commit/c08ea52792699b60af0370949173d9b4d664d3ed))

### Documentation

- Add favicon
  ([`7e4dd52`](https://github.com/kantord/SeaGOAT/commit/7e4dd52a118c1e4dbd4c82dac9f53c99e591eb87))

- Add usage documentation to Readme
  ([`7cc15fa`](https://github.com/kantord/SeaGOAT/commit/7cc15fa7981da761e85eb5605aafdbfd6492e4cc))

- Allow editing documentation files
  ([`6a08d63`](https://github.com/kantord/SeaGOAT/commit/6a08d636c3205213eda3b37cdc38a503befe72ee))

- Reuse readme as docs home
  ([`86cd0ef`](https://github.com/kantord/SeaGOAT/commit/86cd0ef5aefe4dfa8245a6c34cce702f3978e6e3))

- Set up repo_url
  ([`2202f16`](https://github.com/kantord/SeaGOAT/commit/2202f16a1e5ec91e64c8334fc5ecf8c95a612708))

### Features

- Add --version option to cli
  ([`6bf15c9`](https://github.com/kantord/SeaGOAT/commit/6bf15c970811e2cd7a18a9752326ba898073d89b))


## v0.5.6 (2023-07-28)

### Bug Fixes

- **deps**: Update dependency nest-asyncio to v1.5.7
  ([`e292bbe`](https://github.com/kantord/SeaGOAT/commit/e292bbe25b865af707bbb5b200253b9ed4329cdb))

### Chores

- **deps**: Update dependency mkdocs-material to v9.1.20
  ([`ae794b6`](https://github.com/kantord/SeaGOAT/commit/ae794b6863c96aa92633adeadf7db63b0ac99d35))

- **deps**: Update dependency mkdocs-material to v9.1.21
  ([`8e18e00`](https://github.com/kantord/SeaGOAT/commit/8e18e009141c34591b19a365ffb1e33c23d4a38e))

- **deps**: Update dependency pylint to v2.17.5
  ([`5a7e4b7`](https://github.com/kantord/SeaGOAT/commit/5a7e4b7b8936a2f0cab714bf021e6375b0c2edf7))

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.4
  ([`cbb8b22`](https://github.com/kantord/SeaGOAT/commit/cbb8b22d2282647c039417c7ee4fbdb042d1bcb4))

### Continuous Integration

- Set up github pages deployment
  ([`7939a35`](https://github.com/kantord/SeaGOAT/commit/7939a357cc9468aef87f628ced6e84b8301edcf5))

### Documentation

- Add minimal documentation using mkdocs
  ([`d98b065`](https://github.com/kantord/SeaGOAT/commit/d98b06550c914290213fe0ff66a3ebec5ad28f2c))


## v0.5.5 (2023-07-23)

### Bug Fixes

- Print result lines when color is disabled ([#18](https://github.com/kantord/SeaGOAT/pull/18),
  [`fc95cf7`](https://github.com/kantord/SeaGOAT/commit/fc95cf76f1dcde9222d08c0b1cb0a0c5b6529179))

### Chores

- Enable automatically merging dependency updates
  ([`11c6b91`](https://github.com/kantord/SeaGOAT/commit/11c6b91e7e0fbf30d45ab5a3dd479f405b1ccfb5))

- **deps**: Update actions/checkout action to v3
  ([`44f74f3`](https://github.com/kantord/SeaGOAT/commit/44f74f3ac7bda530abd3b0961923bf665949be30))

- **deps**: Update actions/setup-python action to v4
  ([`25d9223`](https://github.com/kantord/SeaGOAT/commit/25d9223138a31e1924200a10934da31215ef1882))

- **deps**: Update dependency pyright to v1.1.318
  ([#39](https://github.com/kantord/SeaGOAT/pull/39),
  [`aaabd65`](https://github.com/kantord/SeaGOAT/commit/aaabd65c4ce9a301b1ba5e752c2a06741a905126))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update dependency syrupy to v4.0.8 ([#36](https://github.com/kantord/SeaGOAT/pull/36),
  [`b1eab92`](https://github.com/kantord/SeaGOAT/commit/b1eab92cfa7d04caa20942684562a1ab59a42f52))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.2
  ([#37](https://github.com/kantord/SeaGOAT/pull/37),
  [`fe7e39b`](https://github.com/kantord/SeaGOAT/commit/fe7e39b2a9d08d1c4f335653b88b77ba7a03f05e))

Co-authored-by: renovate[bot] <29139614+renovate[bot]@users.noreply.github.com>

- **deps**: Update python-semantic-release/python-semantic-release action to v8.0.3
  ([`8e14cb6`](https://github.com/kantord/SeaGOAT/commit/8e14cb67acd131ae65c23b3a6d31cf09bf1ac895))


## v0.5.4 (2023-07-20)

### Bug Fixes

- Fix version handling ([#34](https://github.com/kantord/SeaGOAT/pull/34),
  [`1418ab7`](https://github.com/kantord/SeaGOAT/commit/1418ab7217a2851a29c21ce3df6999f25160c7bc))

### Refactoring

- Remove redundant pytest-ordering ([#33](https://github.com/kantord/SeaGOAT/pull/33),
  [`4995ef0`](https://github.com/kantord/SeaGOAT/commit/4995ef0c63dedf037e4256be4075a091381fb8c5))

* refactor: remove redundant pytest-ordering

* fix: fix version handling


## v0.5.3 (2023-07-19)

### Bug Fixes

- Fix package version in pypi ([#31](https://github.com/kantord/SeaGOAT/pull/31),
  [`aaaeda7`](https://github.com/kantord/SeaGOAT/commit/aaaeda747d5f4a57aa901aff9429629f40cef700))


## v0.5.2 (2023-07-19)

### Bug Fixes

- Fix build for semantic release ([#30](https://github.com/kantord/SeaGOAT/pull/30),
  [`4e93c88`](https://github.com/kantord/SeaGOAT/commit/4e93c88db5180d82f3fcdb7ffa36d4e17a816772))


## v0.5.1 (2023-07-19)

### Bug Fixes

- Server reported as running when process died
  ([`2758c18`](https://github.com/kantord/SeaGOAT/commit/2758c181b637e5eb1d947992b43bd5ea7611d8d2))


## v0.5.0 (2023-07-19)

### Chores

- Improve test output format
  ([`dbaa873`](https://github.com/kantord/SeaGOAT/commit/dbaa8732217330df3c801e5d71021a182a2497a1))

- Only test changed files
  ([`cd5892b`](https://github.com/kantord/SeaGOAT/commit/cd5892b46aba52fa1592c1251230c8ac0a7c901c))

- Update dependencies
  ([`7f48ea1`](https://github.com/kantord/SeaGOAT/commit/7f48ea18e3a9f7e562a5d138fb31a4e9d8beb149))

### Continuous Integration

- Add id to release step
  ([`afddc91`](https://github.com/kantord/SeaGOAT/commit/afddc91d5c5a9754be83f1f8886dc92e3fdcfc91))

### Features

- Allow getting server status in JSON
  ([`0a9210d`](https://github.com/kantord/SeaGOAT/commit/0a9210d145679b5e298283e162ce5a03a82bf4c9))

### Testing

- Reduce logging level of chromadb in pytest
  ([`fff8693`](https://github.com/kantord/SeaGOAT/commit/fff869375bd4f510c14bbb181471da147b6a8ee9))

- Run fast tests first
  ([`c7c60cf`](https://github.com/kantord/SeaGOAT/commit/c7c60cfa5085cb51faf3194450b3fcf7aff03720))


## v0.4.0 (2023-07-18)

### Continuous Integration

- Fix pypi release
  ([`6877972`](https://github.com/kantord/SeaGOAT/commit/68779722fa2517aded9ad21d05f5cf854cff58d7))

### Features

- Add improved documentation to cli
  ([`02c10b4`](https://github.com/kantord/SeaGOAT/commit/02c10b41130fe21ae3f6ccf835079e123dd57ace))

### Testing

- Move server fixture to conftest
  ([`d510e87`](https://github.com/kantord/SeaGOAT/commit/d510e87ef7c2dbfab464e929703ba2b4299e7be3))


## v0.3.1 (2023-07-18)

### Bug Fixes

- Use importlib.metadata for getting the version
  ([`d0c442c`](https://github.com/kantord/SeaGOAT/commit/d0c442cb63aa6dcfe8640c4bc02bb42df788528a))

### Chores

- Add setuptools as a dependency
  ([`efc23a3`](https://github.com/kantord/SeaGOAT/commit/efc23a3cd58cfd1d1555fd24a597c17c33036166))

it's needed because pkg_resources is used

- Don't markdownlint CHANGELOG.md
  ([`005fe21`](https://github.com/kantord/SeaGOAT/commit/005fe21d1b1bab7b2e43ddb1e9c148d224df1136))

### Continuous Integration

- Add a timeout for tests
  ([`edea9cc`](https://github.com/kantord/SeaGOAT/commit/edea9cc72eec9533938ec852540b398dabe0ec8e))

- Make pytest verbose
  ([`834c1e1`](https://github.com/kantord/SeaGOAT/commit/834c1e18a242880d962727905838132508c4f2a5))

- Show console output in real time in pytest
  ([`573bd72`](https://github.com/kantord/SeaGOAT/commit/573bd7245448313700d78d031f43550862315a71))


## v0.3.0 (2023-07-18)

### Continuous Integration

- Release to pypi
  ([`8531561`](https://github.com/kantord/SeaGOAT/commit/8531561226e134b1b6fcb8d94294f91c6df70649))

### Features

- Reveal seagoat version in query response
  ([`cd5c0ba`](https://github.com/kantord/SeaGOAT/commit/cd5c0ba86e75062a10a25118c68a0598bb5d9c13))


## v0.2.1 (2023-07-18)

### Bug Fixes

- Fix server imports
  ([`7d01530`](https://github.com/kantord/SeaGOAT/commit/7d015305582bb5a674b7abc7be1e12311bc18a04))


## v0.1.0 (2023-07-18)

### Bug Fixes

- Avoid division by zero when calculating file score
  ([`2a29cd1`](https://github.com/kantord/SeaGOAT/commit/2a29cd15c5fac605f98d559cac20d3bf4533a8dc))

- Avoid infinite recursion when saving cache
  ([`8fffec2`](https://github.com/kantord/SeaGOAT/commit/8fffec29ed1ceb3df4c9ba61e5e42fece25e62ea))

- Correctly recalculate score over time
  ([`9d7c716`](https://github.com/kantord/SeaGOAT/commit/9d7c716befc66da6ccc7860698f25fda46eb7c5d))

- Disable chromadb telemetry
  ([`1392c27`](https://github.com/kantord/SeaGOAT/commit/1392c27d2f0a4d6bf2a935a278a5251c84f8cc1d))

- Fix import style in manual testing file
  ([`7af3247`](https://github.com/kantord/SeaGOAT/commit/7af32470b7b0c43a5fbb541b1e8ac8849ae446c6))

- Fix minor problems with how the prompt is displayed
  ([`0fecb8b`](https://github.com/kantord/SeaGOAT/commit/0fecb8bb6df69eedaf409f6957b15c50c9bcb620))

- Fix path for ripgrep source
  ([`00aecf0`](https://github.com/kantord/SeaGOAT/commit/00aecf0bd95f825c34725af916f8afa1b2c79f50))

### Chores

- Add pre-commit to simplify the CI
  ([`9d527cf`](https://github.com/kantord/SeaGOAT/commit/9d527cfe8a797aa19abd7a170fb3065d401caee0))

- Add pytest-watch
  ([`d2e97d9`](https://github.com/kantord/SeaGOAT/commit/d2e97d9956ad4a467110470546b4a9e1d3be8f35))

- Add some basic dependencies
  ([`680ce4a`](https://github.com/kantord/SeaGOAT/commit/680ce4a3ec56e7ea29423b0cfa88234187dc1b2a))

- Add tqdm dependency
  ([`ea32062`](https://github.com/kantord/SeaGOAT/commit/ea320623ad8c90ec24eb1ca6e3a55a8c9416d16d))

- Release new version
  ([`dc29537`](https://github.com/kantord/SeaGOAT/commit/dc295372787583cd8825899c951568f630558a11))

- Rename project to seagoat
  ([`51c3415`](https://github.com/kantord/SeaGOAT/commit/51c3415e55d07ee31fd0361aca23bb3fa5678b17))

- Set license field in the package
  ([`3469a2e`](https://github.com/kantord/SeaGOAT/commit/3469a2e71b3e065d08141e130715c3737495379a))

- Set up basic test framework
  ([`107fb7f`](https://github.com/kantord/SeaGOAT/commit/107fb7f351a15664a24b60b7ee02e8944f05162c))

- Set up semantic-release
  ([`74e4085`](https://github.com/kantord/SeaGOAT/commit/74e40859faa469ae813944de31c4ff54e9e64615))

### Continuous Integration

- Add markdown linting
  ([`45a7c1e`](https://github.com/kantord/SeaGOAT/commit/45a7c1ec2a95c75125dd73c99d5a9b8febeee1a4))

- Add pylint for code style tests
  ([`6b5c02c`](https://github.com/kantord/SeaGOAT/commit/6b5c02cceb3cdb6f53820ef712204d74ea314f22))

- Add pyright
  ([`b6ba07b`](https://github.com/kantord/SeaGOAT/commit/b6ba07b9833d32b113eaba025cab5486e295c9f3))

- Auto format yaml files
  ([`d01e233`](https://github.com/kantord/SeaGOAT/commit/d01e2331520e0ccbb91a23284dca1fa9df3a3f30))

- Fix test running in ci
  ([`6c7aed6`](https://github.com/kantord/SeaGOAT/commit/6c7aed6f2ac338d08f273f6d763ebc27a862300b))

- Install ripgrep
  ([`06e2fe9`](https://github.com/kantord/SeaGOAT/commit/06e2fe9e6e637c47c2de18d5ec7e9a4d5b1fc803))

- Run tests in ci
  ([`c6b3c2c`](https://github.com/kantord/SeaGOAT/commit/c6b3c2cf55ec45e1ace8d7b0fb7a5c6c5a720eac))

- Test code formatting
  ([`ed3e68a`](https://github.com/kantord/SeaGOAT/commit/ed3e68a8ac92c2d1ba515932288d0ba08a048e57))

- Test on osx
  ([`4e22195`](https://github.com/kantord/SeaGOAT/commit/4e22195d180156fa636205725ca076a54aaab064))

- Test on windows
  ([`09bdde0`](https://github.com/kantord/SeaGOAT/commit/09bdde0217b73bb8761cf961090f9899d5e11533))

### Documentation

- Add license
  ([`cdef01c`](https://github.com/kantord/SeaGOAT/commit/cdef01c2965abf9d91619bcbe6cb582d4a4569b8))

- Add ripgrep as a requirement
  ([`822bd19`](https://github.com/kantord/SeaGOAT/commit/822bd197f28aec03d1e3f6823c0d256bdc2c23b0))

- Add some minimal documentation
  ([`6b1aebd`](https://github.com/kantord/SeaGOAT/commit/6b1aebd734f4237f011154b74e2e02e6d5988c71))

### Features

- Add click library for CLI
  ([`c4ace51`](https://github.com/kantord/SeaGOAT/commit/c4ace51f92e0de520706b601da49458974187ed2))

- Add grep style command line api
  ([`b904b28`](https://github.com/kantord/SeaGOAT/commit/b904b2800feef2004ad03f4be7dbcf9808538577))

- Add more lines of context if needed for relevance
  ([`27e9660`](https://github.com/kantord/SeaGOAT/commit/27e966087bd106d06b50a4e15eb9fb53d9b5a1cf))

- Add seagoat script
  ([`56cfdf1`](https://github.com/kantord/SeaGOAT/commit/56cfdf112a237f548fc80badc616f9db93a7186f))

- Add seagoat-server
  ([`df55e71`](https://github.com/kantord/SeaGOAT/commit/df55e71e64936fa39173aa3e58305e22fdd697ee))

- Add simple interactive main command
  ([`7b846e9`](https://github.com/kantord/SeaGOAT/commit/7b846e9f4029acc8810b8be3a374e91eaab26f06))

- Add syntax highlighting
  ([`100a57f`](https://github.com/kantord/SeaGOAT/commit/100a57f53f347b18cf6b51170cd6c0d755b1492c))

- Allow querying results using chromadb
  ([`ae5dbea`](https://github.com/kantord/SeaGOAT/commit/ae5dbeace1626e0d340099c21420b9ce8fb4be0a))

- Allow querying using vector embeddings
  ([`c9d7338`](https://github.com/kantord/SeaGOAT/commit/c9d73383e6ee4d4b4f6f4e8e617fd08350d99634))

- Allow returning list of files
  ([`3bac9dd`](https://github.com/kantord/SeaGOAT/commit/3bac9dda7d48acf164710b864232c95ac0270ee2))

- Allow testing with local repositories
  ([`b4b1cd7`](https://github.com/kantord/SeaGOAT/commit/b4b1cd74a9ca1f8ddb308adc9806733b56519e95))

- Avoid failing when cache is damaged
  ([`d8b1c42`](https://github.com/kantord/SeaGOAT/commit/d8b1c42f8ea0a57fb659af6b1995087dff270ac6))

- Be more strict ignoring irrelevant lines
  ([`d41b4e7`](https://github.com/kantord/SeaGOAT/commit/d41b4e7ac42c18932ee04615695e185a73a7b70c))

- Cache vector embeddings
  ([`8626f93`](https://github.com/kantord/SeaGOAT/commit/8626f938aa134e96d54cc4a2de89ae3e011db0e3))

- Collect commit messages
  ([`50f08ee`](https://github.com/kantord/SeaGOAT/commit/50f08ee90824fc261825a4c302b8805a15c92aab))

- Consider file edit frequency in final sort
  ([`7e5ff3e`](https://github.com/kantord/SeaGOAT/commit/7e5ff3e7e634a4b5c51da8201527ff75ae55ecf6))

- Do not create chunks for lines with little content
  ([`63bd3c8`](https://github.com/kantord/SeaGOAT/commit/63bd3c8a4044dea0730c2bfb9330662ef91aafdf))

- Don't analyze same commit twice
  ([`726bb18`](https://github.com/kantord/SeaGOAT/commit/726bb1855bc5da386d20724351d3f0cec326545c))

- Enable getting metadata from File
  ([`e082c10`](https://github.com/kantord/SeaGOAT/commit/e082c1028c88970855efbe702d42d5983b1f0ea5))

- Fetch ripgrep and chromadb at the same time
  ([`bd7de64`](https://github.com/kantord/SeaGOAT/commit/bd7de649f9f57538697850a08d98a8fff4e6f17c))

- Give extra score to exact matches
  ([`5ee1d8b`](https://github.com/kantord/SeaGOAT/commit/5ee1d8b824376b61d94116c89ecf5754617f7197))

- Group results by file
  ([`3323b2b`](https://github.com/kantord/SeaGOAT/commit/3323b2baf662682716b236491358e7bd09660268))

- Ignore unsupported files also in ripgrep results
  ([`6eb75f6`](https://github.com/kantord/SeaGOAT/commit/6eb75f6c5defde4c75f43474c92a6ce40b2cf84d))

- Include at least 20% of files
  ([`10541e4`](https://github.com/kantord/SeaGOAT/commit/10541e4bb6dcf7b4318e976e3f3dff8fb441af0c))

- Include results from ripgrep as well as chromadb
  ([`d9ff761`](https://github.com/kantord/SeaGOAT/commit/d9ff761745679649f3323cc068c90476b84c8412))

- List files from all branches
  ([`116f6e8`](https://github.com/kantord/SeaGOAT/commit/116f6e8f7650fae3fd71b34c337940600e4e83ca))

- Only cache supported file types
  ([`192dc53`](https://github.com/kantord/SeaGOAT/commit/192dc539bdaf2d5d22462f6422a4d6c23b84717e))

- Persist cache between different sessions
  ([`3192679`](https://github.com/kantord/SeaGOAT/commit/31926791a849b069ce4f1b825f9291def9cc2dda))

- Prioritize including more files in the results
  ([`af7b2b3`](https://github.com/kantord/SeaGOAT/commit/af7b2b3a8f4bc0b583e4d9906814da76701e22a6))

- Prioritize recently changed files
  ([`c338c6f`](https://github.com/kantord/SeaGOAT/commit/c338c6f2bd80bc32d651f6f1841d2dd7853b6718))

- Query results in real time
  ([`36e34b8`](https://github.com/kantord/SeaGOAT/commit/36e34b8a5072e853aff9ef027c17de2ed1ab1752))

- Remove interactive mode
  ([`85388d4`](https://github.com/kantord/SeaGOAT/commit/85388d42ace22542691a69bcfb712a2ecf4b9b35))

- Return frequently changed files first
  ([`8076547`](https://github.com/kantord/SeaGOAT/commit/8076547798afd5c61a229074658e1ddd5b680049))

- Save cursor location before printing
  ([`37c4f58`](https://github.com/kantord/SeaGOAT/commit/37c4f58e1675112cd9c262cecd35d5b69065d2e7))

- Show continous fragments visually
  ([`337e560`](https://github.com/kantord/SeaGOAT/commit/337e560ef1f0e33c2dfc8c70eb6fa848ee61fe92))

- Simplify prompt
  ([`2866251`](https://github.com/kantord/SeaGOAT/commit/286625182973296b7733106ad13ca485e327e5c4))

- Sort files based on the best line in the file
  ([`1cba384`](https://github.com/kantord/SeaGOAT/commit/1cba384df89137571430517cf9c6f41af0a3d685))

### Performance Improvements

- Improve highlight performance
  ([`1507166`](https://github.com/kantord/SeaGOAT/commit/15071662c43476066a2a6fd767cdf9937475b91a))

- Use server to make all queries
  ([`c07d3cb`](https://github.com/kantord/SeaGOAT/commit/c07d3cbaa37d8d93b0099b3a023300ae1a42a651))

### Refactoring

- Extract _format_chunk_summary()
  ([`90fe7f9`](https://github.com/kantord/SeaGOAT/commit/90fe7f9af50f5d0de06cb67c445a5d55636125fd))

- Extract _get_all_commits
  ([`c40c372`](https://github.com/kantord/SeaGOAT/commit/c40c372f5ddc5dbba9801b8ed0373b136da82c04))

- Extract _get_chunk_for_line
  ([`ba2c292`](https://github.com/kantord/SeaGOAT/commit/ba2c2922307b77fed8256e2955f5b662bbf1d33c))

- Extract _get_file_lines()
  ([`8a0b5e7`](https://github.com/kantord/SeaGOAT/commit/8a0b5e7a99ab1ae83c2b4e7109f83e6704e893bd))

- Extract _sort_files
  ([`df2190e`](https://github.com/kantord/SeaGOAT/commit/df2190efc3c8454bb458a3673e4b8b2c5468a931))

- Extract add_file_change_commit()
  ([`54434a8`](https://github.com/kantord/SeaGOAT/commit/54434a861003248176069d537edbcd39bf770ff1))

Initial commit for Markdown file

Update to Markdown file

Initial commit for Python file

Update to Python file

Initial commit for another Python file

Initial commit for JavaScript file

Update to JavaScript file

Second update to JavaScript file

- Extract cache logic to separate class
  ([`4d75f7e`](https://github.com/kantord/SeaGOAT/commit/4d75f7e4b80158121d21096957a02bb21bdabe25))

- Extract get_score()
  ([`ec986a1`](https://github.com/kantord/SeaGOAT/commit/ec986a10be41f903265ecd0d282f7fdca9c973ce))

- Extract Repository class
  ([`43352fc`](https://github.com/kantord/SeaGOAT/commit/43352fcade163e25d56eba71fa41cba47a01a402))

- Extract ResultLine
  ([`c267a4e`](https://github.com/kantord/SeaGOAT/commit/c267a4e3a54cc7b100cf317c42edaaeeeed70f6f))

- Extract ripgrep fetcher to a separate file
  ([`0b43a40`](https://github.com/kantord/SeaGOAT/commit/0b43a4015f14f90080a9458650c9a8b20a55bb31))

- Move commit analysis to File
  ([`a29d2ce`](https://github.com/kantord/SeaGOAT/commit/a29d2cecb5f7d7f34c9b9bfc2b59c7cc17494316))

- Move file class to separate file
  ([`5a1a592`](https://github.com/kantord/SeaGOAT/commit/5a1a5927422c505fee49d55bce9cbc174af61156))

- Remove unused pylint ignore comment
  ([`f37c4bd`](https://github.com/kantord/SeaGOAT/commit/f37c4bd85fd970c85ce305a345291067681c9ef7))

- Remove useless methods
  ([`8bd3542`](https://github.com/kantord/SeaGOAT/commit/8bd35429d1dc1b9f17e14bbcd7866ee9e8411859))

- Rename analyze_files to analyze_codebase
  ([`cbff894`](https://github.com/kantord/SeaGOAT/commit/cbff8940d103fa4d4e616b3baee90af235ba8e86))

- Rename Codector class to Engine
  ([`d40d1cb`](https://github.com/kantord/SeaGOAT/commit/d40d1cba7156a3f92f5846453e567ed5377a7a2e))

- Rename test_engine to test_repo_analysis
  ([`d32feb4`](https://github.com/kantord/SeaGOAT/commit/d32feb4e265484064339f858ec88b5163d1fa6dd))

- Simplify cache logic
  ([`b85a914`](https://github.com/kantord/SeaGOAT/commit/b85a914d66e6b654ac74c40487820c43bec54a49))

- Simplify getting metadata for each file
  ([`b37d7a5`](https://github.com/kantord/SeaGOAT/commit/b37d7a587bfc37006433e2dcc4f14f83c702ff62))

### Testing

- Add fake git repo fixture
  ([`8b50561`](https://github.com/kantord/SeaGOAT/commit/8b50561782241134e12011a269ef0078625c83d0))

- Allow reusing commit authors
  ([`98fd476`](https://github.com/kantord/SeaGOAT/commit/98fd476d3deafa372fd3a8fd41df9fd32e1a95a5))
