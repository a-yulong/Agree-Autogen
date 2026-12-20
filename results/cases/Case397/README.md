# Case397

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case396/) · [Next](../Case398/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 126.91 | 7,488 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 46.11 | 5,198 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 112.74 | 8,005 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 126.08 | 7,839 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 163.46 | 14,931 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.46 | 11,019 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 104.75 | 6,438 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 111.58 | 8,719 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 108.94 | 9,974 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 102.15 | 6,647 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.62 | 6,303 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.93 | 5,395 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 86.52 | 5,254 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 88.73 | 6,078 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 132.98 | 15,517 | — |
