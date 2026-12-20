# Case364

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case363/) · [Next](../Case365/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 150.51 | 8,845 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 75.31 | 7,338 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.65 | 9,347 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.83 | 9,221 | 4.625 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 178.94 | 17,626 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.19 | 46,196 | 4.625 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 112.30 | 7,888 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 116.28 | 9,838 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 128.90 | 10,466 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 201.38 | 25,739 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 3 → 0 | 1 | 138.38 | 18,802 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 4 → 0 | 1 | 147.89 | 18,808 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 1 | 127.68 | 13,494 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 1 → 1 | 5 | 284.92 | 29,987 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 231.57 | 32,759 | — |
