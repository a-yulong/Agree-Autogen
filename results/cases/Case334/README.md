# Case334

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case333/) · [Next](../Case335/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 147.80 | 12,587 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 56.39 | 7,466 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 196.41 | 30,837 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 193.95 | 12,850 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 219.50 | 23,316 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 173.12 | 48,398 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.51 | 11,592 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 160.60 | 14,120 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 128.27 | 15,023 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.72 | 8,561 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 112.53 | 10,100 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 103.68 | 6,600 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.00 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 151.03 | 10,783 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 164.01 | 21,014 | — |
