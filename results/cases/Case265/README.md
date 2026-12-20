# Case265

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case264/) · [Next](../Case266/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 176.41 | 14,457 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 123.70 | 7,061 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 193.94 | 25,218 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 278.75 | 14,598 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 733.46 | 26,918 | 4.275 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 180.24 | 28,633 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 157.90 | 13,428 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.54 | 15,676 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 154.31 | 16,359 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.62 | 8,375 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 130.02 | 12,152 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.35 | 6,767 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 154.06 | 12,203 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 130.07 | 13,014 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 240.31 | 22,509 | — |
