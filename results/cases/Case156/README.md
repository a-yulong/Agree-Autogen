# Case156

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case155/) · [Next](../Case157/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 158.01 | 7,046 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 98.26 | 3,393 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 117.30 | 7,172 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 180.07 | 7,126 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 176.35 | 13,389 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 153.49 | 44,962 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 113.51 | 6,032 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 101.96 | 7,289 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.82 | 8,130 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 7 → 0 | 1 | 150.79 | 12,085 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 111.33 | 6,008 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.21 | 5,077 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.15 | 4,821 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 101.43 | 5,640 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 196.19 | 20,430 | — |
