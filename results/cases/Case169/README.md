# Case169

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case168/) · [Next](../Case170/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 150.46 | 7,866 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 49.16 | 3,480 | 4.125 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.29 | 9,083 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 165.53 | 8,075 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 338.77 | 17,052 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 163.04 | 45,392 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 118.17 | 6,909 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 115.17 | 9,148 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 153.94 | 10,194 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.65 | 6,464 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 131.58 | 6,924 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.17 | 5,712 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.28 | 5,731 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 133.56 | 6,488 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 126.41 | 13,671 | — |
