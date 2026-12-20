# Case452

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case451/) · [Next](../Case453/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 198.07 | 23,604 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 81.56 | 16,948 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 2 | 254.57 | 42,661 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 130.58 | 7,686 | 3.025 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 100.24 | 6,523 | 3.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 409.60 | 80,553 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 245.04 | 21,920 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 209.27 | 25,436 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 178.22 | 27,058 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 145.90 | 20,058 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 192.21 | 20,808 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 139.54 | 17,717 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 152.93 | 19,468 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 145.74 | 15,455 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 230.99 | 37,701 | — |
