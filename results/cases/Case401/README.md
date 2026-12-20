# Case401

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case400/) · [Next](../Case402/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The A component shall bound the Alpha3 output at every evaluation step. The Alpha3 value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 124.63 | 7,542 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 44.37 | 5,198 | 3.825 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 109.56 | 7,829 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 147.61 | 7,766 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 163.01 | 14,693 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 146.52 | 34,562 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 103.31 | 6,573 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 110.25 | 8,746 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 103.81 | 9,834 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 113.38 | 6,638 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.34 | 6,252 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.67 | 5,471 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 104.24 | 5,304 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.34 | 6,270 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 231.38 | 14,106 | — |
