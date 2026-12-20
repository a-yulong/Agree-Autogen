# Case133

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case132/) · [Next](../Case134/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.96 | 7,827 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 52.07 | 3,382 | 4.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.86 | 8,442 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 157.88 | 8,022 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 146.49 | 17,067 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 165.76 | 45,708 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.40 | 6,919 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 115.21 | 9,201 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 100.79 | 10,226 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 94.44 | 6,490 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.78 | 6,749 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.63 | 5,688 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.24 | 5,749 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.37 | 6,488 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 171.24 | 13,604 | — |
