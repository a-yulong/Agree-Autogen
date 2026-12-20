# Case359

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case358/) · [Next](../Case360/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 122.56 | 8,312 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 60.08 | 7,349 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 105.19 | 9,329 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 75.70 | 4,727 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 178.75 | 17,221 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 151.76 | 45,517 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 111.65 | 7,676 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 114.49 | 9,674 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 118.20 | 10,610 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.19 | 7,567 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 102.43 | 7,385 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 106.39 | 6,414 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 100.66 | 6,221 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 92.07 | 6,703 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 139.24 | 19,766 | — |
