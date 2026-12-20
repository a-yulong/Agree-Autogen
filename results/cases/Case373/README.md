# Case373

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case372/) · [Next](../Case374/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 151.25 | 12,978 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 57.89 | 7,494 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 111.02 | 13,106 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 85.37 | 5,848 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 262.06 | 23,197 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 168.85 | 48,076 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.47 | 11,761 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 176.08 | 13,968 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 133.75 | 15,023 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.09 | 8,483 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 133.39 | 10,010 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.00 | 6,584 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 132.36 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.19 | 10,644 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 149.35 | 20,388 | — |
