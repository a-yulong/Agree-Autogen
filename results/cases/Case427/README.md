# Case427

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case426/) · [Next](../Case428/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall assert closed whenever lock is true. If lock is false, this requirement imposes no additional condition on closed.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 120.95 | 8,012 | 4.825 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 61.84 | 7,056 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 179.11 | 23,178 | 4.825 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 133.71 | 8,504 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 113.30 | 8,017 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 144.99 | 44,961 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.53 | 7,068 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 115.41 | 8,953 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 139.81 | 9,849 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.16 | 6,810 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 153.95 | 7,315 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.17 | 5,729 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 84.75 | 6,357 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.69 | 7,195 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 166.62 | 20,977 | — |
