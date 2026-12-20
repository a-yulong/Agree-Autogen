# Case374

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case373/) · [Next](../Case375/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.96 | 12,613 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 15 → 15 | 0 | 63.82 | 7,453 | 3.325 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 134.41 | 13,165 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 263.94 | 12,898 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 435.90 | 61,939 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 169.60 | 25,803 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 146.82 | 11,705 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.47 | 13,847 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.62 | 14,833 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.55 | 8,541 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 139.08 | 10,091 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.67 | 6,652 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 136.43 | 10,374 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 131.31 | 10,792 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 209.24 | 20,234 | — |
