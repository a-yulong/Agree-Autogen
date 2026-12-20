# Case244

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case243/) · [Next](../Case245/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 141.82 | 8,273 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 58 → 58 | 0 | 66.30 | 6,598 | 3.600 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.05 | 8,696 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 163.80 | 8,481 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 65.18 | 5,186 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 153.05 | 45,405 | 4.300 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 182.48 | 15,214 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 135.29 | 9,136 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.16 | 9,396 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 135.59 | 14,632 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 7 → 8 | 5 | 404.31 | 80,057 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 148.28 | 14,282 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.24 | 6,070 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 96.66 | 7,106 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 250.38 | 21,141 | — |
