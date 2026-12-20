# Case351

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case350/) · [Next](../Case352/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 117.36 | 8,260 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 372.09 | 7,349 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 103.32 | 8,801 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 158.54 | 9,232 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 298.68 | 1,666 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 225.66 | 11,942 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.22 | 7,653 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 118.67 | 10,415 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 115.41 | 10,882 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.88 | 7,683 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.95 | 7,453 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 89.26 | 6,534 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.89 | 6,221 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.96 | 6,683 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 227.05 | 19,695 | — |
