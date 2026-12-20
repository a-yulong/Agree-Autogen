# Case025

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case024/) · [Next](../Case026/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The temp_control component shall define the implementation-level signal routing for temp_control.i. In the implementation layer, temp_control.i shall route signal flow from temp1 to voter.tempin1 through c0 and signal flow from temp2 to voter.tempin2 through c1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 9 → 0 | 5 | 447.54 | 52,182 | 3.775 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 42.93 | 1,777 | 3.975 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 4 | 320.39 | 34,434 | 4.750 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 72.02 | 3,680 | 3.200 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 62.02 | 4,161 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 260.65 | 33,901 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 6 → 0 | 2 | 233.75 | 20,790 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 9 → 0 | 2 | 203.62 | 26,487 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 11 → 0 | 2 | 215.74 | 27,220 | — |
| [Without model analysis](no_model.txt) | Failed validation | 11 → 21 | 5 | 411.14 | 65,546 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 4 | 338.65 | 44,507 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 14 → 0 | 2 | 213.86 | 26,500 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 6 → 0 | 5 | 316.06 | 37,340 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 6 → 0 | 1 | 154.84 | 11,109 | — |
| [Full AADL context](full_context.txt) | Failed validation | 12 → 20 | 5 | 385.98 | 65,890 | — |
