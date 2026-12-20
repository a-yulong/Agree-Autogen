# Case136

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case135/) · [Next](../Case137/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.29 | 6,895 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 45.59 | 3,378 | 2.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.87 | 7,305 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.41 | 7,135 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 144.01 | 12,869 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 172.32 | 45,018 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 95.23 | 6,088 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 89.43 | 7,298 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 100.35 | 7,955 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 151.76 | 13,366 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.93 | 6,153 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.45 | 5,069 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.23 | 4,702 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 92.43 | 5,453 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 2 | 200.38 | 29,808 | — |
