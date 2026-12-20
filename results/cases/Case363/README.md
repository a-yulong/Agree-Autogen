# Case363

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case362/) · [Next](../Case364/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.24 | 9,355 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 57.18 | 7,349 | 2.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 95.47 | 8,632 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 80.29 | 4,693 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 42.19 | 4,556 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.50 | 45,584 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 121.85 | 7,504 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 110.83 | 9,541 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 131.32 | 11,453 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.75 | 7,742 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 99.57 | 7,445 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 85.97 | 6,432 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 92.42 | 6,221 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 2 | 190.45 | 15,110 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 191.47 | 19,515 | — |
