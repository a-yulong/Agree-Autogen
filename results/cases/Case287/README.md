# Case287

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case286/) · [Next](../Case288/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.19 | 12,415 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 65.63 | 7,422 | 2.525 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 129.09 | 13,058 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 203.43 | 12,488 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 398.76 | 61,514 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 246.40 | 26,238 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 163.47 | 11,221 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 150.56 | 13,392 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.33 | 14,151 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 93.85 | 8,637 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 151.69 | 9,868 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.46 | 6,689 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 112.33 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 126.99 | 10,617 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 242.78 | 21,186 | — |
