# Case411

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case410/) · [Next](../Case412/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The partition2_process component shall operate under a bounded input condition for samplingin. The environment shall keep samplingin greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 46 → 97 | 5 | 374.15 | 109,433 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 42 → 42 | 0 | 55.33 | 6,935 | 4.475 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 46 → 97 | 5 | 346.61 | 104,181 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 46 → 97 | 5 | 435.37 | 92,628 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 48.71 | 4,907 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 46 → 97 | 5 | 1018.34 | 253,974 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 46 → 97 | 5 | 386.60 | 93,789 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 46 → 97 | 5 | 433.83 | 108,075 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 49 → 100 | 5 | 384.87 | 120,466 | — |
| [Without model analysis](no_model.txt) | Failed validation | 46 → 97 | 5 | 321.62 | 111,604 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 49 → 100 | 5 | 321.31 | 113,123 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 49 → 100 | 5 | 306.06 | 113,652 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 46 → 97 | 5 | 270.71 | 82,127 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 46 → 97 | 5 | 291.73 | 61,788 | — |
| [Full AADL context](full_context.txt) | Failed validation | 51 → 97 | 5 | 375.95 | 138,110 | — |
