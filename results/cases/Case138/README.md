# Case138

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case137/) · [Next](../Case139/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.95 | 7,790 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 12 → 12 | 0 | 50.67 | 3,456 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 154.81 | 15,575 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 80.15 | 3,996 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 155.74 | 16,804 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.49 | 44,261 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.03 | 6,860 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 100.67 | 9,220 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 100.75 | 10,444 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.20 | 6,428 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.82 | 6,927 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.45 | 5,796 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 91.48 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 95.20 | 6,511 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 128.82 | 13,838 | — |
