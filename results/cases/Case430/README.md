# Case430

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case429/) · [Next](../Case431/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_int component shall assert cll whenever door2 is true. If door2 is false, this requirement imposes no additional condition on cll.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 123.45 | 7,315 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 5 → 5 | 0 | 108.04 | 7,130 | 4.475 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 189.81 | 29,940 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 134.88 | 7,581 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 153.96 | 16,187 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 126.48 | 43,603 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 102.25 | 6,608 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 141.45 | 8,321 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 109.24 | 8,616 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.33 | 6,568 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 95.55 | 6,421 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.32 | 5,655 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 79.78 | 5,158 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.18 | 6,149 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 180.49 | 20,999 | — |
