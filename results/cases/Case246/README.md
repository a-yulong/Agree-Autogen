# Case246

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case245/) · [Next](../Case247/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 4 → 0 | 1 | 231.22 | 18,143 | 4.050 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 35 → 35 | 0 | 62.98 | 7,087 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 125.90 | 9,730 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.00 | 9,232 | 3.875 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 98.95 | 5,270 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 175.28 | 46,497 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 197.67 | 16,549 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 4 → 0 | 1 | 201.28 | 23,081 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 5 → 0 | 1 | 210.95 | 20,176 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 140.31 | 15,149 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 28 → 0 | 1 | 155.42 | 20,893 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 80.83 | 5,883 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.54 | 7,020 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 5 → 0 | 1 | 145.36 | 12,563 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 212.24 | 37,850 | — |
