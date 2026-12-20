# Case380

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case379/) · [Next](../Case381/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 119.45 | 9,120 | 4.900 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 78.92 | 6,091 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 143.95 | 16,584 | 4.625 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 150.04 | 9,359 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 153.77 | 17,715 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 174.79 | 46,660 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 118.04 | 8,412 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 123.16 | 10,104 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 126.41 | 10,600 | — |
| [Without model analysis](no_model.txt) | Failed validation | 4 → 3 | 5 | 305.17 | 52,888 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 1 → 0 | 1 | 144.90 | 17,853 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.94 | 6,613 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 1 → 0 | 2 | 169.86 | 19,040 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 104.65 | 7,404 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 4 | 306.24 | 68,460 | — |
