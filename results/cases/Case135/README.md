# Case135

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case134/) · [Next](../Case136/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 144.38 | 6,864 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 44.94 | 3,415 | 4.050 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.67 | 7,235 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 155.15 | 7,008 | 4.825 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 303.71 | 35,216 | 4.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 179.03 | 45,890 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.30 | 5,837 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 95.05 | 7,378 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 95.00 | 7,883 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 201.82 | 19,199 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 98.15 | 6,043 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 6 → 0 | 1 | 142.46 | 11,640 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.76 | 4,695 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 126.58 | 5,467 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 164.73 | 13,279 | — |
