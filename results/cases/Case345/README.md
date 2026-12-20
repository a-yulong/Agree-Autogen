# Case345

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case344/) · [Next](../Case346/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.39 | 12,797 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 113.72 | 7,533 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 113.63 | 13,287 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 170.40 | 12,800 | 4.900 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 181.90 | 6,582 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 226.26 | 48,544 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 151.31 | 11,558 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 133.94 | 13,809 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 133.26 | 14,895 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 111.84 | 8,533 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 149.47 | 10,124 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.29 | 6,633 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.70 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 169.96 | 10,802 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 169.20 | 18,718 | — |
