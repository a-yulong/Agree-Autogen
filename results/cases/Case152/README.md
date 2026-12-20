# Case152

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case151/) · [Next](../Case153/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 128.08 | 6,899 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 47.89 | 3,375 | 3.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.84 | 7,297 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 147.70 | 7,038 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 141.15 | 13,240 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 147.31 | 43,665 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.13 | 5,935 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 121.30 | 7,680 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 94.29 | 8,072 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 151.03 | 11,533 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 110.84 | 5,996 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 133.44 | 10,427 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.07 | 4,643 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.38 | 5,617 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 207.91 | 21,020 | — |
