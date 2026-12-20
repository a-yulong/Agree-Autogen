# Case412

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case411/) · [Next](../Case413/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The sensor_temperature_thread component shall bound the tempout output at every evaluation step. The tempout value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 46 → 97 | 5 | 351.46 | 109,539 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 44 → 44 | 0 | 50.53 | 6,995 | 4.300 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 42 → 97 | 5 | 337.21 | 99,005 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 46 → 97 | 5 | 447.47 | 97,654 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 42 → 97 | 5 | 635.23 | 114,177 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 46 → 97 | 5 | 732.87 | 236,716 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 46 → 97 | 5 | 374.74 | 103,673 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 46 → 97 | 5 | 379.97 | 111,180 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 46 → 97 | 5 | 360.85 | 115,284 | — |
| [Without model analysis](no_model.txt) | Failed validation | 46 → 97 | 5 | 371.76 | 115,297 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 46 → 97 | 5 | 309.47 | 98,573 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 46 → 97 | 5 | 341.89 | 106,700 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 46 → 97 | 5 | 294.08 | 82,694 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 46 → 97 | 5 | 282.47 | 60,116 | — |
| [Full AADL context](full_context.txt) | Failed validation | 46 → 97 | 5 | 341.58 | 134,497 | — |
