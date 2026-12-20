# Case349

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case348/) · [Next](../Case350/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.48 | 12,727 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 112.79 | 7,410 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 113.81 | 13,314 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 195.43 | 12,799 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 317.04 | 0 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 267.36 | 15,970 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.60 | 11,666 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.99 | 13,921 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 151.44 | 14,880 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.86 | 8,376 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 148.55 | 10,010 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 107.40 | 6,769 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.76 | 10,374 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 116.60 | 10,963 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 120.11 | 18,869 | — |
