# Case234

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case233/) · [Next](../Case235/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a Boolean input condition on engine_running. The environment shall provide engine_running as true whenever this contract is evaluated.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 207.00 | 9,111 | 4.475 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 59.69 | 7,065 | 4.325 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 133.23 | 9,623 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 195.31 | 9,274 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 431.23 | 50,768 | 4.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.68 | 22,651 | 4.900 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 1 | 152.27 | 16,028 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 5 → 0 | 1 | 207.52 | 19,937 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 157.33 | 10,932 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 141.83 | 15,193 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 111.59 | 7,909 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.67 | 6,088 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 147.50 | 12,895 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 120.84 | 7,816 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 4 → 0 | 1 | 219.06 | 34,757 | — |
