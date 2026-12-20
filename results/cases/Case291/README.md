# Case291

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case290/) · [Next](../Case292/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 211.32 | 12,606 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 115.60 | 7,422 | 3.850 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 141.14 | 13,016 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 207.63 | 12,417 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 443.75 | 61,380 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 181.89 | 48,693 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 147.98 | 11,216 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.02 | 13,515 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 134.83 | 13,959 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 97.33 | 8,683 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.26 | 9,893 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.01 | 6,791 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 103.07 | 9,989 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 111.14 | 10,683 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 239.08 | 21,012 | — |
