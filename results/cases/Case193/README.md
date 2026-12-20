# Case193

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case192/) · [Next](../Case194/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall derive the Boolean output D1_ecam_info from D1_dps. When D1_dps is greater than 0, D1_ecam_info shall be true; otherwise D1_ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 214.83 | 14,464 | 4.875 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 166.16 | 7,031 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 208.13 | 35,247 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 258.23 | 14,634 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 289.88 | 26,970 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 192.40 | 50,588 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 153.68 | 13,438 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 218.33 | 15,720 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 303.06 | 16,439 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.02 | 8,125 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.11 | 12,158 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.93 | 6,612 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 116.90 | 12,216 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 209.15 | 13,048 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 328.78 | 22,512 | — |
