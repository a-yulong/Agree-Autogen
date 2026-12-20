# Case355

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case354/) · [Next](../Case356/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 132.03 | 8,515 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 11 → 11 | 0 | 112.08 | 7,482 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 103.57 | 8,552 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 137.03 | 9,223 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 329.88 | 48,260 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 156.78 | 45,102 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 114.17 | 7,413 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 109.40 | 9,669 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 111.72 | 10,836 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.68 | 7,742 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.15 | 7,429 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 85.00 | 6,401 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.61 | 6,287 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 103.04 | 6,721 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 271.70 | 19,850 | — |
