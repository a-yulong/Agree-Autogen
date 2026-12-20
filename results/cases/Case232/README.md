# Case232

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case231/) · [Next](../Case233/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 149.58 | 8,693 | 4.125 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 60.59 | 7,035 | 4.525 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 106.73 | 8,606 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 164.73 | 8,521 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 130.92 | 5,184 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 164.57 | 45,220 | 4.250 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 119.28 | 7,277 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.06 | 9,290 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 164.76 | 10,381 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 143.99 | 14,685 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 7 → 4 | 5 | 319.04 | 65,392 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.21 | 6,120 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 96.36 | 6,070 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.77 | 7,259 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 219.44 | 37,770 | — |
