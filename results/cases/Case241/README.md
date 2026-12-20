# Case241

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case240/) · [Next](../Case242/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 190.50 | 14,506 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 59.48 | 7,061 | 3.525 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 233.89 | 35,131 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 246.91 | 9,433 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 296.03 | 28,248 | 4.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 177.07 | 44,741 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 175.42 | 13,462 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 203.30 | 15,682 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 180.30 | 16,396 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 87.80 | 8,237 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 155.65 | 12,091 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 80.73 | 6,511 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 190.46 | 12,223 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 132.16 | 13,002 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 170.02 | 22,569 | — |
