# Case026

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case025/) · [Next](../Case027/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The temp_control component shall define the implementation-level data routing and execution constraints for temp_control.i. In the implementation layer, temp_control.i shall route signal flow from temp1 to voter.tempin1 through c0 and signal flow from temp2 to voter.tempin2 through c1. Additionally, temp_control.i shall use immediate communication timing on connection c0, use immediate communication timing on connection c1, use immediate communication timing on connection c2, and use immediate communication timing on connection c3.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 6 → 0 | 1 | 242.97 | 17,385 | 3.475 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 39.43 | 1,762 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 8 → 8 | 5 | 346.61 | 49,819 | 3.775 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 61.38 | 4,353 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 42.41 | 4,574 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 249.02 | 15,820 | 4.775 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 12 → 0 | 1 | 175.10 | 17,519 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 12 → 0 | 1 | 173.37 | 20,573 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 7 → 0 | 1 | 166.04 | 20,446 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 18 → 0 | 4 | 379.99 | 58,073 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 2 | 219.55 | 26,248 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 14 → 0 | 4 | 341.61 | 48,799 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 153.82 | 13,604 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.55 | 7,140 | — |
| [Full AADL context](full_context.txt) | Failed validation | 18 → 8 | 5 | 412.52 | 68,017 | — |
