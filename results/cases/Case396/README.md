# Case396

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case395/) · [Next](../Case397/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Producer_Th component shall operate under a bounded input condition for Data_In. The environment shall keep Data_In greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 122.80 | 7,585 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 41.41 | 5,179 | 3.675 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.11 | 8,085 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 152.53 | 8,002 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 151.10 | 14,732 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 160.28 | 11,650 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 109.40 | 6,420 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 107.11 | 8,646 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 106.03 | 9,051 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 90.52 | 6,695 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 12 → 0 | 1 | 156.00 | 14,007 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.62 | 5,647 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 98.77 | 5,351 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.65 | 6,370 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 147.49 | 15,633 | — |
