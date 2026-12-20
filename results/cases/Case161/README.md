# Case161

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case160/) · [Next](../Case162/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 130.05 | 7,920 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 83.18 | 3,387 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.68 | 8,552 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 61.46 | 3,927 | 2.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 152.45 | 18,761 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 207.78 | 46,695 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 113.83 | 6,901 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.43 | 9,085 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 107.24 | 10,216 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 102.46 | 6,499 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.06 | 6,899 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.82 | 5,744 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 91.07 | 5,727 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 92.10 | 6,539 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 152.87 | 13,731 | — |
