# Case158

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case157/) · [Next](../Case159/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 146.34 | 7,833 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 43.21 | 3,375 | 4.100 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.02 | 8,484 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 59.79 | 3,906 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 300.77 | 47,068 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 198.60 | 46,201 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 106.41 | 6,870 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 121.47 | 9,225 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.64 | 10,186 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 110.07 | 6,509 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 122.37 | 6,969 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.91 | 5,569 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.67 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.53 | 6,530 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 240.24 | 13,646 | — |
