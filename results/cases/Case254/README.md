# Case254

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case253/) · [Next](../Case255/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall propagate the Boolean control state from D1_engine_running to D1_ecam_info. The D1_ecam_info output shall be true exactly when D1_engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 179.38 | 14,348 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 156.30 | 7,052 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 139.74 | 15,584 | 4.275 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 263.74 | 14,477 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 619.50 | 11,446 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 146.70 | 17,025 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 192.79 | 13,214 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 262.72 | 15,728 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 222.05 | 15,939 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 102.19 | 8,043 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 165.51 | 11,922 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.84 | 6,481 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 124.79 | 12,156 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 183.08 | 12,981 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 170.36 | 22,416 | — |
