# Case153

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case152/) · [Next](../Case154/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the speed output at every evaluation step. The speed value shall be greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 124.77 | 7,861 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 63.38 | 5,084 | 2.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 122.42 | 9,108 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 166.01 | 8,112 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 162.64 | 16,350 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.25 | 45,806 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 110.23 | 6,916 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 97.64 | 9,268 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 117.83 | 10,194 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 116.58 | 6,754 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 117.46 | 6,913 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.89 | 5,647 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.26 | 5,731 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 98.87 | 6,473 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 166.95 | 13,788 | — |
