# Case217

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case216/) · [Next](../Case218/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 179.51 | 14,578 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.75 | 7,061 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 259.74 | 34,829 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 361.03 | 14,692 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 575.33 | 28,069 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 197.07 | 51,022 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.52 | 13,436 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.64 | 15,818 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 185.16 | 16,242 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 90.63 | 8,165 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 128.47 | 11,925 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.41 | 6,672 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 118.38 | 12,243 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 127.80 | 13,006 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 188.52 | 23,881 | — |
