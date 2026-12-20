# Retrieval sources

| Module | Content | Entries |
| --- | --- | ---: |
| [Ksyn](processed/ksyn/syntax_rules.jsonl) | AGREE syntax, types, temporal expressions, AADL scope and annex placement | 35 |
| [Kexp](processed/kexp/agree_code_knowledge_dataset.txt) | AADL component declarations with AGREE contracts | 12 |
| [Kdef](processed/kdef/defensive_rules.jsonl) | Common generation errors and corresponding corrections | 34 |

Each Ksyn entry identifies its source in the language standard, user guide, grammar, validator or project template. Each Kexp example spans a complete package so the enclosing declaration remains visible alongside its contract.

The [retriever](../src/agree_autogen/refactor/rag_bundle.py) adds six expression patterns to Kexp and four built-in constraints to Kdef. Longer entries are split into overlapping passages. By default, the retriever combines keyword overlap with cosine similarity from `all-MiniLM-L6-v2` and selects up to three items per module.

Generation and integration each call the language model to summarize the selected material for their task. Repair planning uses the reported errors and extracts syntax and expression references from the retrieved material.

See the [source inventory](sources.yaml), [retrieval settings](../configs/rag.yaml) and [knowledge-base tests](../tests/test_knowledge_release.py).
