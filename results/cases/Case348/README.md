# Case348

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case347/) · [Next](../Case349/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 1 → 0 | 1 | 165.51 | 17,037 | 3.800 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 123.26 | 7,338 | 4.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 156.92 | 16,309 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 141.23 | 9,249 | 4.625 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 318.27 | 17,575 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 176.11 | 46,324 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 1 | 166.92 | 14,976 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.30 | 10,085 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 116.14 | 10,387 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 107.03 | 8,241 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.77 | 7,597 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 1 → 0 | 1 | 136.87 | 18,497 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 2 | 183.53 | 20,290 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 1 → 0 | 1 | 136.50 | 11,847 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 246.71 | 32,817 | — |
