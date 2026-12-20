# Case354

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case353/) · [Next](../Case355/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 171.10 | 12,582 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 60.28 | 7,467 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.44 | 13,261 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 207.29 | 13,060 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 485.25 | 61,249 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 212.53 | 44,646 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 146.66 | 11,760 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.88 | 13,913 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 141.79 | 14,961 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.84 | 8,517 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 167.43 | 10,052 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.60 | 6,725 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 108.40 | 10,374 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 168.25 | 10,741 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 194.02 | 20,289 | — |
