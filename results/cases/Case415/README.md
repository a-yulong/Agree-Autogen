# Case415

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case414/) · [Next](../Case416/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 184.60 | 16,855 | 4.300 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 33 → 33 | 0 | 63.07 | 7,121 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 107.27 | 9,635 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 175.84 | 9,276 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 66.71 | 5,281 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.36 | 45,816 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.87 | 8,257 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 156.30 | 18,758 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 239.14 | 30,054 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.67 | 7,307 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 1 | 135.58 | 18,854 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 39 → 0 | 2 | 210.33 | 33,015 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.84 | 6,822 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 95.57 | 7,795 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 203.03 | 37,840 | — |
