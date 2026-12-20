# Case222

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case221/) · [Next](../Case223/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 2 | 299.59 | 30,333 | 3.700 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 62.06 | 7,070 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 152.28 | 9,676 | 4.900 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 53.74 | 0 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 113.33 | 5,278 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 162.27 | 45,786 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 211.15 | 15,370 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 1 | 230.31 | 18,397 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 156.05 | 19,550 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 108.49 | 7,665 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 131.78 | 8,073 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.22 | 5,951 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 2 | 169.61 | 19,093 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 8 → 0 | 2 | 185.06 | 17,460 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 1 | 249.40 | 38,786 | — |
