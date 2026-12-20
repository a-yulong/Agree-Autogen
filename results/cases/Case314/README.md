# Case314

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case313/) · [Next](../Case315/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.47 | 12,188 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 108.53 | 7,457 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.44 | 13,123 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 220.90 | 12,457 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 296.17 | 23,632 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 166.66 | 28,475 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 128.90 | 11,172 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 126.78 | 13,353 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 125.32 | 13,808 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.55 | 8,546 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.35 | 9,748 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.11 | 6,451 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 123.12 | 9,975 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 131.67 | 10,556 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 251.61 | 20,673 | — |
