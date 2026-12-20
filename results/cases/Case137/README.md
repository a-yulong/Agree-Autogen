# Case137

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case136/) · [Next](../Case138/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 145.54 | 7,836 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 61.47 | 4,920 | 2.400 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.82 | 8,839 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 152.67 | 8,140 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 149.71 | 16,856 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 187.79 | 46,169 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 97.46 | 6,879 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 107.77 | 9,440 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 101.95 | 10,086 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.80 | 6,552 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.68 | 7,049 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 117.55 | 5,745 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 103.07 | 5,727 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 95.08 | 6,549 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 152.53 | 13,715 | — |
