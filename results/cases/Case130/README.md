# Case130

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case129/) · [Next](../Case131/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The hello component shall use the deployment bindings defined for hello.impl. The deployment mapping shall bind node_a to processor cpu_rm.p0 and bind Node_A to memory mem.segment1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 8 → 13 | 5 | 389.12 | 38,316 | 3.800 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 38.45 | 1,599 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 10 | 5 | 326.94 | 40,101 | 3.300 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 45.24 | 3,193 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 2 | 5 | 375.05 | 42,113 | 4.525 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 4 | 0 | 187.91 | 51,451 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 10 → 7 | 5 | 389.24 | 30,350 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 8 → 10 | 5 | 360.03 | 43,958 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 13 | 5 | 308.35 | 43,566 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 11 | 5 | 337.04 | 31,857 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 10 → 0 | 3 | 234.40 | 22,923 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 9 → 5 | 5 | 332.33 | 30,081 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 7 | 5 | 258.72 | 23,711 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 10 → 12 | 5 | 296.23 | 24,243 | — |
| [Full AADL context](full_context.txt) | Failed validation | 8 → 10 | 5 | 336.24 | 49,399 | — |
