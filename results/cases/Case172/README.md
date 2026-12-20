# Case172

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case171/) · [Next](../Case173/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 196.25 | 7,031 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 96.51 | 3,367 | 3.425 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.34 | 7,331 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 177.74 | 7,014 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 4 | 269.35 | 30,021 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.82 | 43,813 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.40 | 5,957 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 166.91 | 7,305 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 166.94 | 8,050 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 113.17 | 6,211 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.49 | 5,884 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.36 | 5,087 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.47 | 4,861 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.14 | 5,551 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 2 | 239.26 | 27,933 | — |
