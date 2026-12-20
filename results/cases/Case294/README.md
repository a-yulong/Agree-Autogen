# Case294

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case293/) · [Next](../Case295/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 181.70 | 12,181 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 129.49 | 7,443 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 125.85 | 13,206 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 239.16 | 12,478 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 214.62 | 23,561 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 175.89 | 48,593 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 134.00 | 11,130 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 171.19 | 13,301 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 151.23 | 13,917 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.68 | 8,451 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 158.71 | 9,844 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.48 | 6,812 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 117.11 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 124.70 | 10,587 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 159.24 | 21,482 | — |
