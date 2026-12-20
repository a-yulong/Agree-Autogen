# Case453

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case452/) · [Next](../Case454/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 239.39 | 23,598 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 66.60 | 16,948 | 3.575 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 3 → 0 | 1 | 167.39 | 22,284 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 223.05 | 20,857 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 218.21 | 23,480 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 450.28 | 71,656 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 228.83 | 21,803 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 245.44 | 25,637 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 192.35 | 27,023 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 166.48 | 19,794 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 241.03 | 20,876 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 158.93 | 17,806 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 150.39 | 19,548 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 147.97 | 15,470 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 198.23 | 34,624 | — |
