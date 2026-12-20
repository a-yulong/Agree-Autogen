# Case422

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case421/) · [Next](../Case423/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 146.74 | 14,465 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 61.37 | 7,061 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 200.75 | 33,676 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 240.08 | 14,529 | 4.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 382.39 | 26,949 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 171.47 | 50,329 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 145.50 | 13,394 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.86 | 15,638 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 173.20 | 16,395 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.92 | 8,167 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 184.36 | 12,114 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.25 | 6,763 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 139.54 | 12,211 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 156.48 | 13,065 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 167.85 | 22,526 | — |
