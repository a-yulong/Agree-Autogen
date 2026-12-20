# Case407

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case406/) · [Next](../Case408/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_throttle_simulation component shall operate under a bounded input condition for speed. The environment shall keep speed greater than or equal to -100 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 242.10 | 15,035 | 4.825 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 66.99 | 8,468 | 4.250 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 184.74 | 15,729 | 4.725 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 2 → 0 | 1 | 274.61 | 15,167 | 4.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 153.80 | 13,097 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 280.54 | 68,417 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 174.72 | 13,333 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 177.52 | 15,904 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 1 | 257.95 | 16,617 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 191.27 | 14,737 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 176.35 | 13,821 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 8 → 0 | 1 | 147.96 | 11,603 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 143.03 | 11,116 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 1 | 141.68 | 8,459 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 5 → 0 | 1 | 189.88 | 21,541 | — |
