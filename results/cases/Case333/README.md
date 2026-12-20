# Case333

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case332/) · [Next](../Case334/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 167.60 | 12,633 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 59.97 | 7,467 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.91 | 13,294 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 181.79 | 12,977 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 276.44 | 24,789 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.48 | 48,608 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 149.79 | 11,614 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 170.53 | 13,858 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 186.96 | 14,921 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.96 | 8,656 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.13 | 9,950 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 116.64 | 6,669 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 115.64 | 10,374 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 151.67 | 10,639 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 220.29 | 20,298 | — |
