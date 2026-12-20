# Case307

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case306/) · [Next](../Case308/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 129.22 | 12,375 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 84.50 | 7,614 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 178.05 | 13,204 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 183.11 | 12,430 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 253.57 | 23,627 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 191.77 | 48,187 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 141.74 | 11,203 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 157.43 | 13,337 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 133.95 | 13,659 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.91 | 8,605 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 154.73 | 9,913 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.71 | 6,527 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 121.00 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 120.98 | 10,566 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 358.73 | 21,325 | — |
