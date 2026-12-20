# Case390

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case389/) · [Next](../Case391/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 116.84 | 7,090 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 44.86 | 5,203 | 4.350 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.78 | 7,385 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 142.50 | 7,329 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 28.62 | 3,669 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 135.77 | 43,603 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 110.57 | 6,391 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 172.98 | 7,573 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 104.34 | 8,740 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.29 | 6,122 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.49 | 5,941 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.90 | 5,071 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.44 | 4,803 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 98.24 | 5,813 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 125.06 | 13,858 | — |
