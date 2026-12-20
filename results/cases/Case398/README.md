# Case398

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case397/) · [Next](../Case399/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The B component shall operate under a bounded input condition for Beta3. The environment shall keep Beta3 greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 135.81 | 7,027 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 43.29 | 5,203 | 4.100 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 110.12 | 7,456 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 144.21 | 7,296 | 4.825 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 180.20 | 13,427 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 202.94 | 14,534 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 99.53 | 6,133 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 105.58 | 7,765 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 102.39 | 8,514 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.12 | 6,239 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 104.35 | 5,969 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.10 | 5,180 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.24 | 4,803 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 108.23 | 5,951 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 143.90 | 14,989 | — |
