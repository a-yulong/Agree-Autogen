# Case438

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case437/) · [Next](../Case439/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Pression component shall bound the P_Output output at every evaluation step. The P_Output value shall be greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 2 → 0 | 1 | 187.73 | 11,765 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 55.25 | 14,979 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 2 → 0 | 1 | 173.23 | 12,827 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 2 → 4 | 5 | 263.76 | 18,589 | 4.900 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 3 → 0 | 1 | 200.34 | 12,484 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 1 | 302.88 | 70,380 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 171.14 | 10,285 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 2 | 244.57 | 19,285 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 2 → 0 | 2 | 234.92 | 21,626 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 2 → 0 | 1 | 153.19 | 11,429 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 2 → 0 | 1 | 131.05 | 10,715 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 150.02 | 10,453 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 2 → 0 | 1 | 124.40 | 7,738 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 2 → 0 | 2 | 171.40 | 10,941 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 156.04 | 15,849 | — |
