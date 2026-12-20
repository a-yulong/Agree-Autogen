# Case344

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case343/) · [Next](../Case345/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 128.13 | 9,087 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 67.39 | 7,338 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 103.32 | 9,478 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 173.94 | 9,303 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 220.85 | 17,759 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 162.36 | 45,722 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 126.98 | 7,826 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 129.74 | 10,259 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.21 | 10,533 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 197.58 | 26,178 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 1 → 0 | 1 | 143.48 | 15,170 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.26 | 7,039 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 1 | 139.05 | 16,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 103.50 | 7,437 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 231.51 | 32,344 | — |
