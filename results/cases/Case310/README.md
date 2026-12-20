# Case310

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case309/) · [Next](../Case311/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 174.30 | 12,229 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 54.52 | 7,420 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 103.54 | 13,079 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 191.46 | 12,495 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 472.62 | 61,138 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 176.45 | 48,505 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 130.44 | 11,100 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 124.23 | 13,399 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 141.30 | 14,041 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 118.75 | 8,486 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 108.68 | 9,978 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.04 | 6,679 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 110.12 | 9,975 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 118.75 | 10,541 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 162.17 | 20,523 | — |
