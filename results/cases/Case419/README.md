# Case419

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case418/) · [Next](../Case420/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 142.47 | 14,348 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 98.65 | 7,054 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 124.39 | 15,234 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 249.22 | 14,443 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 128.55 | 12,511 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 250.02 | 16,561 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 129.53 | 13,396 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.12 | 15,557 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 182.67 | 15,879 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 84.37 | 7,962 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 171.84 | 12,082 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.85 | 6,505 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 131.91 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 152.98 | 13,177 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 186.82 | 24,034 | — |
