# Case203

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case202/) · [Next](../Case204/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 180.14 | 14,454 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 57.92 | 7,054 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 143.99 | 15,356 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 266.13 | 14,468 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 238.15 | 27,817 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.51 | 18,767 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 194.55 | 13,333 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 158.88 | 15,514 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 221.55 | 16,061 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.85 | 7,992 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 153.45 | 11,994 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.04 | 6,502 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 148.81 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 154.53 | 12,986 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 156.40 | 22,098 | — |
