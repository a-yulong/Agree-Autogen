# Case239

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case238/) · [Next](../Case240/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 195.42 | 14,412 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 62.51 | 7,025 | 3.675 |
| Codestral-2508 · Full | Stage error | — | — | 51.97 | 0 | 3.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 264.30 | 14,533 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 435.07 | 26,656 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 153.95 | 16,880 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 190.03 | 13,381 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 160.20 | 15,472 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 174.04 | 15,836 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.01 | 8,094 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 154.47 | 12,019 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.02 | 6,576 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 175.33 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 143.02 | 12,950 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 198.37 | 24,009 | — |
