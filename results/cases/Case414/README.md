# Case414

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case413/) · [Next](../Case415/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.69 | 9,052 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 41 → 41 | 0 | 61.90 | 7,103 | 4.525 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.63 | 9,570 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 173.91 | 9,318 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 445.41 | 51,151 | 4.450 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 145.69 | 45,856 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.83 | 8,077 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 116.12 | 10,068 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.02 | 10,533 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.69 | 7,152 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 114.36 | 8,018 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 84.41 | 6,112 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.97 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.64 | 7,642 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 164.86 | 21,770 | — |
