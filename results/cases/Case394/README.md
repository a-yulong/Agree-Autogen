# Case394

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case393/) · [Next](../Case395/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 125.01 | 7,036 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 54.59 | 5,206 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 114.71 | 7,388 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 144.43 | 7,127 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 82.34 | 3,683 | 2.925 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 176.64 | 12,555 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 108.22 | 6,177 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 103.82 | 7,868 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 104.40 | 8,339 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.47 | 6,156 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.41 | 6,049 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 96.70 | 5,029 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 85.85 | 4,804 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 89.34 | 5,848 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 130.42 | 13,938 | — |
