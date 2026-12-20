# Case361

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case360/) · [Next](../Case362/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 158.19 | 12,554 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 68.50 | 7,480 | 4.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.65 | 13,237 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 194.56 | 12,835 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 236.94 | 23,371 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 168.43 | 48,201 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 142.68 | 11,659 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 152.33 | 13,820 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 139.62 | 14,990 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 115.19 | 8,517 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 118.37 | 10,217 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.10 | 6,760 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 112.46 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 141.56 | 10,806 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 189.56 | 20,234 | — |
