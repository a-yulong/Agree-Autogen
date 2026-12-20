# Case144

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case143/) · [Next](../Case145/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_yaw_simulation component shall operate under a bounded input condition for angle. The environment shall keep angle greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.06 | 6,837 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 51.99 | 3,401 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 108.40 | 7,230 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 157.15 | 7,157 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 156.91 | 13,241 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 148.45 | 43,621 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.20 | 5,984 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 94.77 | 7,543 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 102.21 | 7,962 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 7 → 0 | 1 | 146.62 | 12,098 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 152.38 | 5,913 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.16 | 5,032 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.58 | 4,898 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 107.11 | 5,669 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 192.59 | 20,965 | — |
