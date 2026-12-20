# Case406

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case405/) · [Next](../Case407/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 202.29 | 15,937 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 68.69 | 8,347 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 3 → 0 | 1 | 174.94 | 15,622 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 42.36 | 4,013 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 3 → 1 | 5 | 334.47 | 48,296 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 289.97 | 72,723 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 163.71 | 14,491 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 165.18 | 17,815 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 203.94 | 21,121 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 153.16 | 14,004 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 142.66 | 14,940 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 148.38 | 13,102 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 173.04 | 13,567 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 156.36 | 10,241 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 184.88 | 23,177 | — |
