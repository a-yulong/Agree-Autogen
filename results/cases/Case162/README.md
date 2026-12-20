# Case162

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case161/) · [Next](../Case163/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 149.96 | 7,843 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 71.76 | 3,387 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 155.16 | 17,489 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 163.60 | 8,086 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 303.13 | 47,721 | 4.700 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.96 | 44,446 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 114.63 | 6,858 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.33 | 9,174 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 124.73 | 10,300 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.93 | 6,524 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 105.30 | 7,023 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.64 | 5,631 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 111.09 | 5,897 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.98 | 6,459 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 140.89 | 13,729 | — |
