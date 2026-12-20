# Case366

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case365/) · [Next](../Case367/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 177.44 | 12,549 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 62.33 | 7,467 | 4.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 105.43 | 13,177 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 251.13 | 12,845 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 224.95 | 23,311 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 177.79 | 48,671 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 134.50 | 11,606 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 164.81 | 13,878 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 140.89 | 14,940 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.59 | 8,528 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.15 | 10,098 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.68 | 6,757 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 138.11 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 143.56 | 10,756 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 231.90 | 20,287 | — |
