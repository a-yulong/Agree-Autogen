# Case139

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case138/) · [Next](../Case140/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.00 | 6,847 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 6 → 6 | 0 | 44.65 | 3,433 | 3.825 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.00 | 7,300 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.58 | 7,245 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 138.48 | 13,436 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 147.76 | 43,287 | 4.725 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.44 | 5,958 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 100.21 | 7,354 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 102.37 | 7,914 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.47 | 6,120 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 96.14 | 6,038 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 150.15 | 10,439 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 90.53 | 4,697 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 90.77 | 5,418 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 122.72 | 12,023 | — |
