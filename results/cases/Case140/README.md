# Case140

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case139/) · [Next](../Case141/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 134.76 | 7,212 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 47.35 | 3,386 | 3.875 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.13 | 7,186 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 148.63 | 7,097 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 145.15 | 13,262 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 149.94 | 43,906 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 102.53 | 6,000 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.84 | 7,333 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 91.68 | 7,936 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 147.72 | 11,687 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.75 | 5,939 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 115.47 | 5,107 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.62 | 4,802 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 98.91 | 5,529 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 2 | 209.03 | 28,430 | — |
