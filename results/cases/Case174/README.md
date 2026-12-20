# Case174

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case173/) · [Next](../Case175/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.51 | 8,930 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 65.32 | 7,118 | 4.575 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 333.23 | 47,678 | 4.125 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 179.86 | 9,316 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 69.52 | 5,284 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.90 | 46,082 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 128.92 | 8,139 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.09 | 10,257 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 147.09 | 10,704 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.52 | 7,329 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 1 | 169.28 | 18,920 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.02 | 6,076 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 130.34 | 12,828 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 107.86 | 7,822 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 168.02 | 21,737 | — |
