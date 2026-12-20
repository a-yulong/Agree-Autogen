# Case340

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case339/) · [Next](../Case341/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 115.82 | 9,103 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 49.81 | 7,415 | 4.500 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 111.02 | 9,262 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 142.90 | 9,370 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 141.74 | 17,665 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.80 | 46,463 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 121.44 | 7,879 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 1 | 168.81 | 18,902 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 1 → 0 | 1 | 173.14 | 19,856 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 1 | 160.32 | 17,322 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 1 | 173.18 | 16,749 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 157.49 | 18,440 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.58 | 6,617 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 1 → 0 | 4 | 237.85 | 25,437 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 251.11 | 35,907 | — |
