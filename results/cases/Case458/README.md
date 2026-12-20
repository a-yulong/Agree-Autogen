# Case458

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case457/) · [Next](../Case459/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 115.91 | 7,173 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 65.71 | 5,206 | 4.175 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 135.74 | 11,978 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.93 | 7,447 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 331.78 | 25,097 | 4.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 136.65 | 43,754 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 110.22 | 6,171 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 107.70 | 8,560 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.56 | 9,323 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 85.80 | 6,246 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 192.46 | 6,294 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.84 | 5,598 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 86.59 | 4,815 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.48 | 5,643 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 160.49 | 15,013 | — |
