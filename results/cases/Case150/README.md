# Case150

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case149/) · [Next](../Case151/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 137.62 | 7,966 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 51.00 | 3,479 | 3.150 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 129.45 | 8,470 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 64.02 | 3,986 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 167.82 | 18,734 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 190.26 | 46,999 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 119.60 | 6,824 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 97.64 | 9,111 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 108.94 | 10,043 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.38 | 6,554 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 127.10 | 7,029 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.14 | 5,709 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.28 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 108.44 | 6,493 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 211.27 | 13,666 | — |
