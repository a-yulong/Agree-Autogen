# Case341

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case340/) · [Next](../Case342/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 158.10 | 12,591 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 54.49 | 7,467 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 111.57 | 13,380 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 204.29 | 12,862 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 181.36 | 23,415 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.75 | 48,642 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 132.03 | 11,552 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 139.49 | 13,899 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.35 | 14,914 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 106.57 | 8,588 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 172.33 | 10,124 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.82 | 6,532 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 109.04 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 153.76 | 10,707 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 154.06 | 20,304 | — |
