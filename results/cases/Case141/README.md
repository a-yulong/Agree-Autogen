# Case141

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case140/) · [Next](../Case142/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 149.64 | 8,010 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 60.92 | 4,788 | 1.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 115.67 | 9,193 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 142.34 | 8,289 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 175.15 | 16,529 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 165.03 | 44,882 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 94.97 | 6,810 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.44 | 9,191 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 104.71 | 10,307 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 108.92 | 6,696 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.61 | 6,973 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.90 | 5,614 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.80 | 5,731 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 106.34 | 6,426 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 177.01 | 14,153 | — |
