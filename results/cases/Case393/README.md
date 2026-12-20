# Case393

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case392/) · [Next](../Case394/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 118.54 | 7,422 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 43.13 | 5,198 | 4.225 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 127.49 | 7,897 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 171.04 | 7,921 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 181.63 | 14,720 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 149.58 | 21,242 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 153.75 | 6,550 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 105.33 | 8,845 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 106.59 | 9,829 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.99 | 6,551 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.60 | 6,334 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.25 | 5,620 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 79.56 | 5,305 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 98.67 | 6,133 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 143.01 | 15,518 | — |
