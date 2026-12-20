# Case317

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case316/) · [Next](../Case318/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for Compas_Input. The environment shall keep Compas_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 199.63 | 12,487 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 117.73 | 7,422 | 4.075 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.14 | 13,205 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 196.56 | 12,518 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 198.89 | 23,570 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.82 | 16,871 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 122.43 | 11,201 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 129.05 | 13,521 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 138.43 | 13,856 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.03 | 8,436 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 154.26 | 9,822 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.88 | 6,460 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 128.77 | 9,978 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 128.27 | 10,614 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 282.52 | 20,560 | — |
