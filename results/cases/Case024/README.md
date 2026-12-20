# Case024

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case023/) · [Next](../Case025/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The temp_control component shall define the implementation-level data routing and execution constraints for temp_control.i. In the implementation layer, temp_control.i shall route signal flow from temp1 to voter.tempin1 through c0 and signal flow from temp2 to voter.tempin2 through c1. Additionally, temp_control.i shall use immediate communication timing on connection c0, use immediate communication timing on connection c1, use immediate communication timing on connection c2, and use immediate communication timing on connection c3.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 12 → 12 | 5 | 432.72 | 57,144 | 3.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 38.54 | 1,762 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 6 | 5 | 398.11 | 45,152 | 3.300 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 6 → 0 | 2 | 333.23 | 24,822 | 3.950 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 8 → 8 | 5 | 506.55 | 68,311 | 4.950 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 289.01 | 18,219 | 4.775 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 8 → 0 | 2 | 283.41 | 26,072 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 12 → 0 | 1 | 198.38 | 19,874 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 6 → 0 | 1 | 187.63 | 19,906 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 6 → 0 | 4 | 365.07 | 45,646 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 1 | 183.75 | 14,980 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 14 → 46 | 5 | 454.31 | 72,500 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 1 | 146.29 | 13,032 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 99.08 | 7,250 | — |
| [Full AADL context](full_context.txt) | Failed validation | 18 → 6 | 5 | 442.60 | 70,107 | — |
