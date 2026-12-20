# Case229

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case228/) · [Next](../Case230/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 194.72 | 14,496 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 104.17 | 7,057 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 199.11 | 24,992 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 52.03 | 0 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 247.02 | 28,135 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 187.39 | 50,412 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 155.11 | 13,375 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 139.77 | 15,695 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 177.59 | 16,319 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.69 | 8,079 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 132.55 | 12,335 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 82.03 | 6,578 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 130.49 | 12,243 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 135.96 | 12,985 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 242.85 | 22,535 | — |
