# Case372

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case371/) · [Next](../Case373/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.12 | 9,184 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.24 | 7,338 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 154.34 | 16,160 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.06 | 9,442 | 4.725 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 43.79 | 4,592 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 181.03 | 45,467 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 136.50 | 7,949 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 122.19 | 9,675 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 128.84 | 10,302 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 105.91 | 8,584 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 142.76 | 18,638 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 147.78 | 19,366 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.66 | 6,794 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 292.88 | 30,158 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 144.51 | 20,157 | — |
