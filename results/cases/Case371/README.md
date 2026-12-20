# Case371

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case370/) · [Next](../Case372/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.13 | 9,469 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 61.76 | 7,349 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 98.68 | 8,775 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 156.03 | 9,404 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 183.48 | 17,223 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 187.43 | 24,836 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 125.20 | 7,653 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 157.01 | 17,665 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 131.48 | 10,774 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.42 | 7,698 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.99 | 7,324 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.41 | 6,405 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.28 | 6,126 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.63 | 6,608 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 209.39 | 19,686 | — |
