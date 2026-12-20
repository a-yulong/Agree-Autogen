# Case142

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case141/) · [Next](../Case143/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.83 | 7,730 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 63.60 | 5,058 | 2.825 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 187.82 | 15,552 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 74.87 | 3,868 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 342.49 | 48,329 | 4.850 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 165.72 | 45,119 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 102.04 | 6,823 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 100.88 | 9,111 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 101.11 | 10,165 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.39 | 6,660 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 105.91 | 6,905 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.19 | 5,643 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.27 | 5,713 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.32 | 6,554 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 122.95 | 12,403 | — |
