# Case256

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case255/) · [Next](../Case257/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 126.76 | 8,244 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 69.52 | 7,028 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 1 | 0 | 392.07 | 8,533 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 160.97 | 8,535 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 50.01 | 5,164 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 186.50 | 12,872 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 145.59 | 7,352 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 4 → 0 | 1 | 188.51 | 21,973 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 134.73 | 10,203 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 139.68 | 14,606 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 158.96 | 18,875 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 8 → 0 | 1 | 124.46 | 14,756 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.73 | 6,069 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 4 → 0 | 1 | 145.83 | 11,668 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 231.79 | 35,263 | — |
