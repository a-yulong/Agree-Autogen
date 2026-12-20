# Case357

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case356/) · [Next](../Case358/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 184.37 | 12,465 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 65.26 | 7,421 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 112.30 | 13,069 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 226.47 | 12,850 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 560.81 | 60,734 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.00 | 49,025 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 136.14 | 11,681 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 133.51 | 13,937 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 172.51 | 14,945 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.03 | 8,737 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 139.48 | 10,001 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 110.62 | 6,663 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 104.54 | 10,314 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 152.70 | 10,787 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 207.67 | 20,484 | — |
