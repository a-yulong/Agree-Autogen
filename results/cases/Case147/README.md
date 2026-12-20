# Case147

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case146/) · [Next](../Case148/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 126.43 | 6,856 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 85.52 | 3,391 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.56 | 7,271 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.43 | 7,020 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 300.60 | 34,808 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 150.94 | 43,464 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.36 | 6,023 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 92.84 | 7,503 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 108.86 | 8,049 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 107.06 | 6,003 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.51 | 6,044 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 145.00 | 10,510 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 91.68 | 4,697 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 97.39 | 5,375 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 214.29 | 20,832 | — |
