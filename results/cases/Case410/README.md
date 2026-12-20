# Case410

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case409/) · [Next](../Case411/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The partition1_process component shall bound the samplingout output at every evaluation step. The samplingout value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 46 → 97 | 5 | 387.50 | 99,382 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 41 → 41 | 0 | 68.87 | 6,900 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 42 → 93 | 5 | 311.70 | 95,116 | 4.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 46 → 93 | 5 | 545.76 | 94,657 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 42 → 93 | 5 | 410.10 | 101,475 | 4.100 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 46 → 97 | 5 | 891.19 | 243,361 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 46 → 103 | 5 | 383.11 | 105,236 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 46 → 97 | 5 | 394.98 | 106,108 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 46 → 103 | 5 | 357.96 | 116,906 | — |
| [Without model analysis](no_model.txt) | Failed validation | 46 → 97 | 5 | 321.46 | 106,429 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 51 → 102 | 5 | 327.91 | 110,438 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 51 → 102 | 5 | 357.66 | 111,776 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 46 → 97 | 5 | 271.50 | 76,716 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 46 → 102 | 5 | 305.11 | 60,450 | — |
| [Full AADL context](full_context.txt) | Failed validation | 46 → 97 | 5 | 398.97 | 141,470 | — |
