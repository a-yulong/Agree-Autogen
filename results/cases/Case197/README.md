# Case197

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case196/) · [Next](../Case198/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 153.70 | 9,170 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 35 → 35 | 0 | 108.54 | 7,119 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 182.01 | 9,677 | 4.900 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 181.75 | 9,417 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 163.00 | 18,233 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 158.64 | 26,014 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 150.15 | 8,083 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 158.91 | 10,306 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 139.00 | 10,582 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.77 | 7,146 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 98.55 | 7,966 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.37 | 6,128 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 96.83 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 174.20 | 7,633 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 172.44 | 21,906 | — |
