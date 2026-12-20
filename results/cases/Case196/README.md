# Case196

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case195/) · [Next](../Case197/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 210.75 | 8,175 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 72.19 | 7,035 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 306.69 | 44,474 | 4.400 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 248.17 | 8,514 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 334.80 | 47,770 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.01 | 35,375 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 146.96 | 7,425 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 4 → 0 | 1 | 233.40 | 18,185 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 137.69 | 9,523 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 134.35 | 14,593 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 3 | 235.44 | 36,774 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 8 → 0 | 1 | 161.33 | 18,645 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.66 | 6,419 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 4 → 0 | 1 | 134.51 | 11,614 | — |
| [Full AADL context](full_context.txt) | Failed validation | 4 → 2 | 5 | 375.62 | 100,342 | — |
