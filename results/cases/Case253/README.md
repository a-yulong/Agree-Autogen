# Case253

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case252/) · [Next](../Case254/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 278.52 | 14,655 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 11 → 11 | 0 | 94.74 | 7,105 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 416.26 | 66,006 | 4.575 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 274.68 | 14,650 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 383.08 | 28,609 | 4.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.42 | 18,015 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 167.97 | 13,368 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 180.86 | 15,451 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 220.94 | 16,496 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.74 | 8,057 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.63 | 12,156 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.13 | 6,548 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 158.67 | 12,238 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 150.68 | 13,037 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 171.57 | 22,515 | — |
