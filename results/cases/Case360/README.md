# Case360

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case359/) · [Next](../Case361/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 1 | 196.25 | 17,132 | 3.700 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.01 | 7,338 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 110.06 | 9,189 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 164.22 | 9,362 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 148.84 | 17,616 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.18 | 46,326 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.73 | 8,100 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 114.35 | 9,811 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.26 | 10,558 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 186.13 | 25,582 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 1 → 0 | 2 | 185.63 | 25,793 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 1 → 0 | 1 | 152.55 | 18,670 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 3 → 0 | 1 | 145.37 | 13,184 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 89.63 | 6,976 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 191.27 | 32,575 | — |
