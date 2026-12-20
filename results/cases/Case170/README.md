# Case170

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case169/) · [Next](../Case171/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 142.77 | 7,897 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 75.79 | 3,391 | 3.875 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 131.26 | 9,087 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 183.98 | 8,075 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 171.13 | 16,894 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 183.88 | 45,011 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 104.90 | 6,782 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 138.84 | 9,321 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 136.57 | 10,102 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.40 | 6,592 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 125.07 | 6,945 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.08 | 5,675 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.21 | 5,717 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 174.44 | 6,541 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 146.95 | 13,407 | — |
