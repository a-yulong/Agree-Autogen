# Case455

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case454/) · [Next](../Case456/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The send_data_to_autopilot_task component shall operate under a Boolean input condition on Radio_Ok_Input. The environment shall provide Radio_Ok_Input as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 182.60 | 18,538 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 117.66 | 16,926 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 168.81 | 19,002 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 3 | 5 | 719.41 | 67,491 | 4.775 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 208.00 | 17,793 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 343.17 | 32,711 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 168.92 | 16,908 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 170.87 | 20,146 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 154.52 | 20,775 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 5 → 0 | 1 | 153.58 | 17,396 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 164.34 | 18,954 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 153.76 | 15,884 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 135.53 | 14,663 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 137.55 | 11,416 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 6 → 0 | 2 | 390.70 | 56,005 | — |
