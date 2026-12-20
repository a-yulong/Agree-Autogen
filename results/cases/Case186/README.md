# Case186

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case185/) · [Next](../Case187/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.63 | 9,475 | 3.700 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 45 → 45 | 0 | 64.13 | 7,213 | 4.275 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.56 | 9,584 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 167.61 | 9,145 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 105.68 | 5,292 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.24 | 47,141 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 117.02 | 8,287 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 160.77 | 10,687 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 163.72 | 11,041 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.91 | 7,394 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 102.96 | 8,286 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 16 → 0 | 1 | 133.65 | 16,923 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.30 | 6,953 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 5 → 0 | 1 | 152.39 | 12,476 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 230.44 | 23,064 | — |
