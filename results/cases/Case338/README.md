# Case338

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case337/) · [Next](../Case339/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 185.89 | 12,653 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 88.76 | 7,472 | 4.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 218.39 | 34,012 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 192.94 | 12,944 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 377.17 | 61,279 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 186.38 | 48,370 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 159.84 | 11,644 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 156.37 | 14,093 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 146.40 | 14,903 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.18 | 8,496 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 157.91 | 10,101 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 101.15 | 6,654 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 148.74 | 10,374 | — |
| Without agent strategy guidance | Stage error | — | — | 40.99 | 7,577 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 161.04 | 20,504 | — |
