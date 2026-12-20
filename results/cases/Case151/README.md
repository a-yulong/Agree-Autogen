# Case151

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case150/) · [Next](../Case152/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 133.70 | 6,804 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 7 → 7 | 0 | 47.63 | 3,467 | 3.025 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 112.96 | 7,202 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 164.25 | 7,244 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 141.23 | 12,944 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 1 → 0 | 1 | 526.67 | 65,320 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 105.65 | 5,866 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 97.27 | 7,453 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 90.45 | 7,985 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 109.39 | 6,223 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 106.06 | 6,131 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 3 → 0 | 1 | 133.71 | 10,526 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.34 | 4,686 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.23 | 5,306 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 177.07 | 20,815 | — |
