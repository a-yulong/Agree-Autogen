# Case163

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case162/) · [Next](../Case164/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 131.53 | 6,928 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 47.07 | 3,412 | 3.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 120.48 | 7,277 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 162.55 | 7,028 | 4.725 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 142.79 | 13,043 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.28 | 43,806 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 130.14 | 5,943 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 109.20 | 7,309 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 104.31 | 7,941 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 3 → 0 | 2 | 176.70 | 18,870 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 96.44 | 6,114 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 6 → 0 | 1 | 154.61 | 11,884 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 149.90 | 4,868 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 94.53 | 5,460 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 3 → 0 | 1 | 187.21 | 21,101 | — |
