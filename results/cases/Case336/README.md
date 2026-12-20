# Case336

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case335/) · [Next](../Case337/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 120.15 | 9,392 | 3.300 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 71.74 | 7,338 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 110.75 | 9,426 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 141.76 | 9,307 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 148.15 | 17,555 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.87 | 46,163 | 4.250 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 126.63 | 7,980 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 1 | 164.16 | 18,901 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 1 → 0 | 1 | 182.97 | 20,167 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 141.77 | 17,261 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 1 | 172.75 | 21,533 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.92 | 6,536 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.52 | 6,657 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 297.25 | 30,291 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 259.88 | 32,715 | — |
