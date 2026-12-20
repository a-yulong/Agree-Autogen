# Case431

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case430/) · [Next](../Case432/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The DPS component shall bound the dps1 output at every evaluation step. The dps1 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 111.85 | 6,829 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 59 → 59 | 0 | 63.67 | 7,108 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 107.63 | 7,821 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 124.73 | 7,213 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 180.26 | 12,909 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 137.26 | 44,100 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 115.58 | 6,006 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 138.90 | 8,323 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 125.78 | 9,146 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.85 | 6,526 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 84.46 | 6,364 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.11 | 5,640 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 84.39 | 4,752 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.59 | 5,570 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 180.24 | 20,812 | — |
