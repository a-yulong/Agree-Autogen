# Case342

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case341/) · [Next](../Case343/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.74 | 12,542 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 61.73 | 7,489 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.21 | 13,254 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 202.90 | 12,823 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 271.88 | 23,324 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 195.80 | 48,579 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 139.91 | 11,641 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.16 | 13,901 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 147.86 | 14,759 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.25 | 8,467 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 161.49 | 10,046 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.13 | 6,636 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 104.07 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 182.90 | 10,839 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 157.46 | 20,392 | — |
