# Case323

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case322/) · [Next](../Case324/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 175.54 | 12,259 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 58.90 | 7,422 | 3.750 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.90 | 13,130 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.38 | 12,556 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 230.99 | 23,569 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.09 | 48,359 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 131.02 | 11,201 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 124.92 | 13,374 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 145.87 | 13,912 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 98.35 | 8,343 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 151.33 | 9,882 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 103.84 | 6,559 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.04 | 9,974 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 117.68 | 10,708 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 272.95 | 20,781 | — |
