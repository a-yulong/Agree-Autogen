# Case168

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case167/) · [Next](../Case169/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 131.83 | 7,033 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 73.14 | 3,387 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.40 | 7,206 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 163.24 | 7,066 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 212.29 | 18,243 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 140.38 | 43,626 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 119.40 | 5,986 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 108.28 | 7,604 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 167.19 | 8,121 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 181.43 | 18,896 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 154.41 | 5,978 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 2 | 212.21 | 21,823 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.28 | 4,885 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 89.52 | 5,689 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 200.67 | 20,356 | — |
