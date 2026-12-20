# Case346

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case345/) · [Next](../Case347/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronR_Output output at every evaluation step. The Cde_AileronR_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 1 | 0 | 412.71 | 12,655 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 55.60 | 7,466 | 4.275 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 158.91 | 21,987 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 222.03 | 12,557 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 606.99 | 24,173 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 220.79 | 48,724 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 168.87 | 11,582 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 132.07 | 13,941 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 125.99 | 14,936 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 109.15 | 8,550 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 143.98 | 10,090 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 129.70 | 6,666 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 104.90 | 10,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 123.02 | 10,734 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 248.87 | 20,801 | — |
