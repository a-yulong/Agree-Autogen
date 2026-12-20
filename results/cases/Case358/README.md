# Case358

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case357/) · [Next](../Case359/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.93 | 12,593 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 60.72 | 7,487 | 4.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 116.37 | 13,125 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 226.93 | 12,974 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 402.83 | 24,041 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 213.18 | 48,898 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 136.10 | 11,752 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 140.58 | 13,837 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.64 | 14,819 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.74 | 8,515 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 115.58 | 10,062 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.52 | 6,539 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.22 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 149.57 | 10,758 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 241.45 | 20,289 | — |
