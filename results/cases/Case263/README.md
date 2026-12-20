# Case263

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case262/) · [Next](../Case264/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 176.12 | 14,453 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 61.05 | 7,054 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 142.68 | 15,497 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 253.03 | 14,422 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 285.91 | 26,694 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 226.45 | 16,952 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 153.23 | 13,393 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 157.66 | 15,533 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 159.77 | 15,684 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.34 | 7,954 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 163.17 | 12,055 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.04 | 6,529 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 146.63 | 12,138 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 126.84 | 12,932 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 162.93 | 22,559 | — |
