# Case215

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case214/) · [Next](../Case216/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 157.58 | 14,506 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 11 → 11 | 0 | 151.22 | 7,089 | 4.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 187.04 | 15,409 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 183.40 | 5,379 | 3.200 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 250.85 | 26,641 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 180.98 | 49,782 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 147.51 | 13,355 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 146.92 | 15,532 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 261.89 | 15,752 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 82.71 | 8,160 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 185.09 | 11,851 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.59 | 6,584 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 119.55 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 133.83 | 12,941 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 297.88 | 22,372 | — |
