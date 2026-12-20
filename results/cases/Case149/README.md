# Case149

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case148/) · [Next](../Case150/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.61 | 7,947 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 41.11 | 3,371 | 4.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.12 | 8,759 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 61.43 | 3,985 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 147.48 | 16,912 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 169.56 | 45,514 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.59 | 6,890 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 124.96 | 9,178 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 111.10 | 10,092 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.49 | 6,539 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 112.59 | 6,993 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.39 | 5,680 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.93 | 5,731 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 98.85 | 6,514 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 145.40 | 14,150 | — |
