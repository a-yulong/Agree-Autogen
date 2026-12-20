# Case166

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case165/) · [Next](../Case167/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 143.88 | 7,909 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 73.42 | 3,378 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 159.15 | 15,545 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 58.51 | 3,878 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 172.83 | 16,467 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 167.15 | 45,765 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 115.60 | 6,904 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 140.85 | 9,086 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 149.32 | 10,112 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.13 | 6,536 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.17 | 6,926 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.16 | 5,684 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.81 | 5,653 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.99 | 6,485 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 180.31 | 13,532 | — |
