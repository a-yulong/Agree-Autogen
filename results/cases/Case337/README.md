# Case337

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case336/) · [Next](../Case338/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.18 | 12,537 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 62.73 | 7,471 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 5 | 318.43 | 57,350 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 197.59 | 12,879 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 301.24 | 24,818 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.47 | 48,732 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 3 | 222.05 | 35,178 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 157.33 | 13,837 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 134.55 | 14,998 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 120.13 | 8,498 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 112.96 | 10,063 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.77 | 6,671 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.48 | 10,398 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 110.53 | 10,747 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 214.23 | 20,285 | — |
