# Case404

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case403/) · [Next](../Case405/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Producer_Th component shall operate under a bounded input condition for Data_In. The environment shall keep Data_In greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 119.11 | 7,647 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 45.03 | 5,179 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 104.20 | 8,080 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 152.78 | 7,937 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 161.38 | 14,717 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 132.66 | 43,772 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 1 → 0 | 1 | 156.11 | 11,473 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 104.03 | 8,617 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 20 → 0 | 1 | 172.81 | 19,005 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.63 | 6,693 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.52 | 6,660 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 105.73 | 5,766 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 112.22 | 5,353 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 97.67 | 6,268 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 126.04 | 16,402 | — |
