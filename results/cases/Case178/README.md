# Case178

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case177/) · [Next](../Case179/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 201.15 | 14,346 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 198.34 | 7,153 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 123.82 | 15,388 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 323.20 | 14,469 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 254.96 | 27,990 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 189.74 | 50,021 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 172.57 | 13,400 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 190.14 | 15,432 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 156.57 | 15,730 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.05 | 8,169 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 175.36 | 12,123 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.27 | 6,514 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 117.55 | 12,140 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 118.04 | 12,904 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 202.06 | 23,769 | — |
