# Case369

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case368/) · [Next](../Case370/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 190.51 | 12,636 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 58.52 | 7,463 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 297.33 | 57,248 | 4.525 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 233.65 | 12,915 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 304.19 | 24,388 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 204.37 | 49,068 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 149.69 | 11,627 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 157.72 | 13,868 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.97 | 14,939 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 109.07 | 8,742 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.55 | 10,234 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.99 | 6,703 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.60 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 143.39 | 10,803 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 145.49 | 20,566 | — |
