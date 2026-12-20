# Case054

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case053/) · [Next](../Case055/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The top-level system component Refuel_singleton must assume that the input signal Input is strictly less than 10. The component must guarantee that the output signal timeToRecovery is strictly less than 55.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 4 → 9 | 5 | 366.50 | 38,443 | 3.475 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 10 → 10 | 0 | 42.66 | 1,182 | 3.550 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 95.59 | 7,324 | 3.550 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 4 → 0 | 3 | 307.85 | 23,509 | 3.275 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 41.41 | 6,141 | 2.725 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 166.48 | 11,721 | 3.975 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 4 → 0 | 4 | 290.07 | 30,082 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 4 → 9 | 5 | 370.61 | 36,687 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 4 → 9 | 5 | 434.15 | 46,224 | — |
| [Without model analysis](no_model.txt) | Failed validation | 4 → 9 | 5 | 342.01 | 41,500 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 5 → 0 | 3 | 258.79 | 24,988 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 8 → 25 | 5 | 325.93 | 40,710 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 4 → 9 | 5 | 305.68 | 26,432 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 94.32 | 5,739 | — |
| [Full AADL context](full_context.txt) | Failed validation | 4 → 9 | 5 | 315.92 | 43,988 | — |
