# Case268

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case267/) · [Next](../Case269/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 148.89 | 8,324 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 62.87 | 7,030 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 156.76 | 15,773 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 158.42 | 8,532 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 75.67 | 5,174 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.54 | 36,329 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 128.19 | 7,620 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 129.66 | 9,300 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 4 → 0 | 1 | 170.50 | 19,437 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 135.92 | 14,626 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 141.81 | 18,829 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 148.82 | 17,376 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.45 | 6,411 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 101.25 | 6,908 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 314.58 | 33,930 | — |
