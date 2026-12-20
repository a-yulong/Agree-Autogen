# Case356

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case355/) · [Next](../Case357/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 130.41 | 8,814 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 60.67 | 7,338 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 107.48 | 9,168 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.10 | 9,356 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 180.37 | 17,606 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 163.05 | 45,457 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.22 | 7,750 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 121.45 | 10,287 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 127.28 | 10,496 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 178.79 | 25,845 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 1 → 0 | 1 | 137.36 | 18,724 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.33 | 7,432 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 1 → 0 | 1 | 135.70 | 13,170 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 106.50 | 6,998 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 353.34 | 32,905 | — |
