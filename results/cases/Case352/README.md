# Case352

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case351/) · [Next](../Case353/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 124.47 | 9,087 | 4.725 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 54.95 | 7,338 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 96.81 | 9,402 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.13 | 9,288 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 180.01 | 761 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 217.28 | 12,324 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 119.39 | 7,870 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 139.99 | 10,021 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 119.18 | 10,288 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.07 | 8,622 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 1 | 159.60 | 19,593 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 149.45 | 18,848 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 94.30 | 7,159 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 112.79 | 6,990 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 137.32 | 20,206 | — |
