# Case425

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case424/) · [Next](../Case426/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 119.02 | 8,409 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 64.55 | 7,028 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 98.13 | 8,659 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 131.34 | 8,518 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 127.02 | 5,206 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 145.60 | 44,896 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 149.34 | 18,314 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 115.94 | 9,477 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 107.92 | 9,548 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 159.06 | 18,227 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 88.41 | 7,661 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 131.90 | 13,996 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 88.87 | 6,070 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.78 | 6,812 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 228.17 | 35,449 | — |
