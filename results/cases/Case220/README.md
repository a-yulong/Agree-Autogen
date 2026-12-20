# Case220

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case219/) · [Next](../Case221/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 146.22 | 8,496 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 159.00 | 6,583 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 270.55 | 30,203 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 165.85 | 8,512 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 96.81 | 5,205 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.19 | 45,352 | 4.400 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 127.29 | 7,413 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 171.40 | 8,951 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 4 → 0 | 1 | 172.79 | 18,908 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 2 | 172.79 | 22,059 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 150.99 | 18,958 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 157.49 | 17,363 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.66 | 6,337 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.42 | 7,123 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 222.74 | 34,121 | — |
