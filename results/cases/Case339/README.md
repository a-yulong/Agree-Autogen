# Case339

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case338/) · [Next](../Case340/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 126.18 | 8,462 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.27 | 7,349 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.76 | 8,914 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 65.61 | 4,707 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 181.62 | 17,172 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.56 | 45,348 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 118.07 | 7,318 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 107.17 | 9,655 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 118.73 | 11,117 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.49 | 7,799 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 106.09 | 7,392 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.68 | 6,312 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 81.40 | 6,100 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 97.12 | 6,954 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 214.00 | 19,468 | — |
