# Case409

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case408/) · [Next](../Case410/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The commandboard_receiveinput_thread component shall operate under a bounded input condition for temp. The environment shall keep temp greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 46 → 97 | 5 | 356.38 | 100,351 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 41 → 41 | 0 | 73.70 | 6,901 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 46 → 97 | 5 | 344.86 | 102,953 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 46 → 97 | 5 | 449.63 | 91,365 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 42 → 93 | 5 | 357.78 | 102,661 | 4.300 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 46 → 97 | 5 | 1028.45 | 253,075 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 46 → 97 | 5 | 342.83 | 93,536 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 46 → 97 | 5 | 383.65 | 105,372 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 46 → 97 | 5 | 353.82 | 103,108 | — |
| [Without model analysis](no_model.txt) | Failed validation | 51 → 102 | 5 | 370.94 | 108,962 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 54 → 99 | 5 | 349.79 | 111,051 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 51 → 102 | 5 | 339.22 | 108,016 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 46 → 97 | 5 | 282.10 | 75,604 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 46 → 97 | 5 | 295.48 | 60,704 | — |
| [Full AADL context](full_context.txt) | Failed validation | 51 → 102 | 5 | 377.75 | 141,510 | — |
