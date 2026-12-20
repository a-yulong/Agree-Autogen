# Case370

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case369/) · [Next](../Case371/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 145.73 | 12,587 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 61.86 | 7,489 | 4.300 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.96 | 13,298 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 231.50 | 12,876 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 409.83 | 60,734 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 199.89 | 48,908 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 130.98 | 11,721 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.08 | 13,840 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 170.19 | 14,814 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.49 | 8,527 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 160.07 | 10,113 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.29 | 6,618 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 140.68 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 115.51 | 10,791 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 201.79 | 20,249 | — |
