# Case353

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case352/) · [Next](../Case354/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 161.65 | 12,766 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 58.61 | 7,421 | 3.975 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.49 | 13,108 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 136.87 | 7,686 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 470.50 | 24,936 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 201.74 | 44,554 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 130.86 | 11,694 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.08 | 13,854 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 135.68 | 14,925 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.15 | 8,553 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 158.58 | 10,007 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 85.50 | 6,560 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.79 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 180.53 | 10,829 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 141.79 | 21,130 | — |
