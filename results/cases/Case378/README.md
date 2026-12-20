# Case378

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case377/) · [Next](../Case379/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 205.55 | 12,615 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 52.83 | 7,395 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 134.50 | 13,432 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 222.76 | 12,885 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 188.58 | 23,341 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 188.42 | 48,780 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.45 | 11,619 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 151.59 | 14,258 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 179.89 | 14,780 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.40 | 8,435 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 150.93 | 10,093 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.15 | 6,669 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.52 | 10,356 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 163.30 | 10,811 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 208.47 | 20,261 | — |
