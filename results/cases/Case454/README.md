# Case454

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case453/) · [Next](../Case455/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Interruption_Envoi_Servo component shall bound the Data_Output output at every evaluation step. The Data_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 186.32 | 17,677 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 98.58 | 16,937 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 3 → 0 | 1 | 167.18 | 15,304 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 58.07 | 4,610 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 236.62 | 17,314 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 389.48 | 54,570 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 168.62 | 16,555 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 216.75 | 23,866 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 149.50 | 20,896 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 147.64 | 17,741 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 165.78 | 17,963 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 145.38 | 16,468 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 135.91 | 13,794 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 151.43 | 11,638 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 2 | 318.82 | 52,500 | — |
