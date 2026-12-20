# Case164

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case163/) · [Next](../Case165/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 130.47 | 6,874 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 75.67 | 3,497 | 3.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.53 | 7,400 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 150.76 | 7,127 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 314.91 | 33,970 | 4.950 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.45 | 43,879 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 126.61 | 5,837 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 125.65 | 7,259 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 120.19 | 8,023 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 179.85 | 16,794 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 102.72 | 5,998 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 125.29 | 5,184 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.01 | 4,702 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 20 → 0 | 1 | 133.34 | 8,960 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 173.63 | 20,585 | — |
