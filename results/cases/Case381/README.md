# Case381

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case380/) · [Next](../Case382/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.89 | 7,539 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 47.59 | 5,198 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 111.93 | 7,914 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.86 | 7,834 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 168.28 | 14,961 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 153.30 | 44,592 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 116.97 | 6,386 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 109.16 | 8,822 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.67 | 9,950 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.52 | 6,558 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 126.79 | 6,300 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.72 | 5,556 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.53 | 5,292 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.11 | 6,052 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 159.00 | 14,275 | — |
