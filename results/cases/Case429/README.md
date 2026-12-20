# Case429

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case428/) · [Next](../Case430/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_int component shall propagate the Boolean control state from door1 to cll. The cll output shall be true exactly when door1 is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 116.85 | 7,272 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 8 → 8 | 0 | 71.12 | 7,093 | 4.500 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 228.40 | 30,466 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 142.74 | 7,630 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 215.45 | 16,224 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 128.64 | 44,177 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 105.07 | 6,160 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 111.81 | 9,174 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 114.20 | 9,042 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 90.49 | 6,532 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 85.58 | 6,461 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.86 | 5,723 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 87.19 | 5,386 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 93.27 | 6,279 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 176.14 | 20,990 | — |
