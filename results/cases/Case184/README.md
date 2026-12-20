# Case184

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case183/) · [Next](../Case185/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door component shall operate under a Boolean input condition on de_arrest. The environment shall provide de_arrest as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 139.20 | 8,495 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 66.23 | 7,027 | 4.400 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.90 | 8,829 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 166.01 | 8,528 | 4.175 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 58.27 | 5,189 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 203.95 | 45,425 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 7 → 0 | 5 | 373.56 | 63,195 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.37 | 9,076 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.10 | 9,500 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 132.49 | 14,548 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 7 → 0 | 3 | 248.57 | 36,524 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 8 → 0 | 1 | 140.28 | 15,093 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 89.70 | 6,331 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 96.43 | 7,230 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 242.15 | 34,081 | — |
