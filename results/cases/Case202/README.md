# Case202

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case201/) · [Next](../Case203/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 271.41 | 14,459 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 62.72 | 7,063 | 3.925 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 225.81 | 15,356 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 276.62 | 14,499 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 236.64 | 27,913 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.44 | 18,957 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 200.10 | 13,312 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 222.87 | 15,654 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 272.21 | 15,864 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.06 | 8,009 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 122.87 | 11,919 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.35 | 6,554 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 148.98 | 12,136 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.34 | 12,946 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 178.73 | 22,284 | — |
