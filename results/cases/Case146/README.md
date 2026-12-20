# Case146

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case145/) · [Next](../Case147/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.28 | 7,932 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 46.20 | 3,404 | 3.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 153.04 | 15,489 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 70.17 | 4,026 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 172.01 | 16,797 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.76 | 44,371 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 104.19 | 6,817 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 96.04 | 9,128 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.81 | 10,065 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.89 | 6,556 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.67 | 7,002 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.08 | 5,607 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.32 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.17 | 6,624 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 138.24 | 13,629 | — |
