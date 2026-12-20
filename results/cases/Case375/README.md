# Case375

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case374/) · [Next](../Case376/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.86 | 9,224 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 53.99 | 7,349 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 139.69 | 15,209 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 62.81 | 4,692 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 164.05 | 17,094 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 145.82 | 45,360 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 135.15 | 7,461 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 153.06 | 9,673 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.62 | 10,899 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 6 → 0 | 1 | 142.05 | 16,963 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.18 | 7,395 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 86.70 | 6,529 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 91.76 | 6,221 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.31 | 6,672 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 150.01 | 20,326 | — |
