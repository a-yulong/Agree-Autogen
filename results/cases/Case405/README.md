# Case405

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case404/) · [Next](../Case406/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 236.56 | 17,119 | 3.600 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 12 → 12 | 0 | 61.31 | 8,555 | 2.975 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 165.70 | 17,516 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 63.73 | 3,878 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 3 → 1 | 5 | 394.61 | 52,741 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 267.96 | 72,063 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 3 | 195.31 | 31,254 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 163.98 | 17,811 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 190.71 | 20,830 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 183.24 | 15,566 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 168.81 | 16,495 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 183.70 | 14,554 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 158.49 | 13,624 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 151.87 | 10,270 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 185.18 | 23,294 | — |
