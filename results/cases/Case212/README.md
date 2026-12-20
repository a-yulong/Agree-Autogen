# Case212

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case211/) · [Next](../Case213/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 152.82 | 8,950 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 152.72 | 7,109 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 164.27 | 17,656 | 4.275 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 171.86 | 4,843 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 211.85 | 18,268 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 148.58 | 32,974 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 124.41 | 8,026 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.17 | 10,585 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 120.74 | 10,740 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.90 | 7,440 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 111.66 | 7,961 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.98 | 6,132 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.64 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.55 | 7,587 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 199.28 | 21,542 | — |
