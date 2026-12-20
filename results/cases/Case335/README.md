# Case335

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case334/) · [Next](../Case336/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 115.37 | 9,068 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 56.57 | 7,349 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 102.69 | 8,718 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 166.51 | 9,387 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 289.25 | 42,419 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 162.85 | 45,649 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.75 | 7,334 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 119.45 | 9,624 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 116.73 | 10,835 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.85 | 7,791 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.29 | 7,320 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.99 | 6,495 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.03 | 6,126 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.11 | 6,542 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 141.84 | 17,992 | — |
