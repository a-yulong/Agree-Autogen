# Case258

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case257/) · [Next](../Case259/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 5 → 0 | 1 | 230.27 | 17,669 | 4.125 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 27 → 27 | 0 | 63.62 | 7,154 | 4.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 127.86 | 9,599 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 146.61 | 9,253 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 166.47 | 18,196 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 208.48 | 12,983 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 297.84 | 15,315 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 175.27 | 10,614 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.20 | 10,951 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.24 | 7,473 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 16 → 0 | 1 | 165.95 | 18,910 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.00 | 6,025 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 144.52 | 12,869 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 5 → 0 | 1 | 142.93 | 12,565 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 173.64 | 21,752 | — |
