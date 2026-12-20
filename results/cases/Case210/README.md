# Case210

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case209/) · [Next](../Case211/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 2 | 312.80 | 26,771 | 3.550 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 68.31 | 7,057 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 141.04 | 9,619 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 188.80 | 9,272 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 139.72 | 18,206 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.99 | 14,638 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 205.83 | 8,241 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 154.03 | 10,212 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 239.44 | 30,070 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.91 | 7,209 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 122.90 | 8,054 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.48 | 6,015 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 164.87 | 12,844 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 128.19 | 7,716 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 167.65 | 21,857 | — |
