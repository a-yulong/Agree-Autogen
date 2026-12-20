# Case379

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case378/) · [Next](../Case380/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 2 → 2 | 5 | 361.75 | 43,431 | 4.525 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.35 | 7,349 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 152.96 | 15,229 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 178.59 | 9,297 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 286.56 | 42,254 | 4.800 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.23 | 45,206 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 123.25 | 7,389 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 117.18 | 9,703 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.59 | 10,685 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.69 | 7,620 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 150.86 | 7,401 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.92 | 6,476 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.52 | 6,287 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.02 | 6,688 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 157.78 | 19,528 | — |
