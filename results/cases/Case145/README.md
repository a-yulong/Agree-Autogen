# Case145

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case144/) · [Next](../Case146/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 140.09 | 7,760 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 57.96 | 3,396 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.07 | 8,498 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 188.39 | 8,136 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 58.37 | 4,626 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.88 | 44,817 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 101.79 | 7,030 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 118.35 | 9,199 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 122.08 | 10,245 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.14 | 6,519 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 128.26 | 7,046 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.13 | 5,641 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.70 | 5,731 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.86 | 6,539 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 151.79 | 13,743 | — |
