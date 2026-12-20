# Case376

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case375/) · [Next](../Case377/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 143.05 | 8,958 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 64.52 | 7,338 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 139.66 | 16,249 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 142.75 | 9,324 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 154.94 | 17,569 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 189.70 | 46,463 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 118.35 | 7,954 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 154.69 | 10,330 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 1 → 0 | 2 | 208.25 | 28,289 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 182.51 | 25,829 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 151.27 | 18,747 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.77 | 7,532 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 88.94 | 6,657 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 323.23 | 29,843 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 3 | 379.75 | 56,328 | — |
