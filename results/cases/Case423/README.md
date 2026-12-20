# Case423

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case422/) · [Next](../Case424/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 152.18 | 14,384 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 62.78 | 7,122 | 4.875 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 152.81 | 25,248 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 236.82 | 14,432 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 241.31 | 15,250 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 205.26 | 50,282 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 128.90 | 13,163 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 137.21 | 15,887 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 160.00 | 15,942 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.51 | 8,151 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 136.97 | 12,114 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.18 | 6,399 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 119.51 | 12,161 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 175.95 | 13,015 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 186.96 | 23,863 | — |
