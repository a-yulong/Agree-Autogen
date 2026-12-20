# Case155

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case154/) · [Next](../Case156/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 125.79 | 6,770 | 4.900 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 81.56 | 3,414 | 3.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.39 | 7,245 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 153.09 | 7,241 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 160.07 | 13,020 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 144.99 | 43,146 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 102.70 | 5,944 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 109.58 | 7,350 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 116.06 | 8,104 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 229.26 | 19,240 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 108.78 | 5,947 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.42 | 5,039 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 88.77 | 4,697 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 101.73 | 5,648 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 1 → 0 | 1 | 202.26 | 20,361 | — |
