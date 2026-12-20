# Case368

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case367/) · [Next](../Case369/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 2 | 262.77 | 24,812 | 4.125 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.86 | 7,338 | 3.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 96.49 | 9,246 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 166.27 | 9,400 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 54.05 | 4,537 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 173.30 | 45,734 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 120.65 | 7,860 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 122.58 | 9,745 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 152.66 | 10,317 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.96 | 8,288 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 148.60 | 18,961 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 113.31 | 6,759 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 101.92 | 7,167 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 293.69 | 29,814 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 6 → 0 | 2 | 273.98 | 45,249 | — |
