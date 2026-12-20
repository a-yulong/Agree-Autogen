# Case236

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case235/) · [Next](../Case237/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.07 | 9,037 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 63.27 | 7,149 | 4.600 |
| Codestral-2508 · Full | Stage error | — | — | 52.06 | 0 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 218.39 | 9,220 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 72.24 | 5,213 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 168.91 | 13,465 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.71 | 7,981 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.33 | 10,454 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 159.99 | 10,673 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.67 | 6,984 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.70 | 7,950 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.81 | 6,119 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 109.40 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 123.18 | 7,711 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 263.76 | 21,514 | — |
