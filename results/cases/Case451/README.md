# Case451

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case450/) · [Next](../Case452/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Servo component shall operate under a bounded input condition for Data_Input. The environment shall keep Data_Input greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 201.28 | 10,515 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 63.14 | 14,730 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 160.70 | 11,114 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 220.47 | 10,145 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 163.16 | 11,197 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 329.24 | 54,726 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 293.84 | 9,016 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 177.22 | 11,490 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 158.06 | 12,385 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 148.85 | 10,987 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 136.96 | 9,644 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 5 → 0 | 1 | 153.37 | 9,572 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 139.43 | 6,841 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 126.96 | 7,336 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 167.08 | 14,355 | — |
