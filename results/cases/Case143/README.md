# Case143

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case142/) · [Next](../Case144/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 145.61 | 6,908 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 46.10 | 3,411 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.40 | 7,229 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 184.36 | 7,227 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 148.49 | 13,038 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.33 | 43,907 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 91.69 | 5,950 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 91.30 | 7,445 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 92.76 | 8,020 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 191.25 | 19,435 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.99 | 6,007 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 150.82 | 10,577 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.68 | 4,697 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 107.84 | 5,441 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 171.75 | 13,542 | — |
