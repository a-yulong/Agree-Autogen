# Case007

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case006/) · [Next](../Case008/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Supervisor component shall compute the system's timeToFailure as the minimum of the three subsystems' timeToFailure ports: gcas_timeToFailure, tcas_timeToFailure, and geof_timeToFailure. It shall invoke the composite_nodes library's concurrencyFactor function three times, using the respective subsystems' timeToRecovery values and the computed system timeToFailure to calculate concurrency factors, assigning the results to the output ports p1, p2, and p3. The Supervisor shall guarantee that the system's timeToFailure is greater than the sum of the three subsystems' timeToRecovery values.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 4 | 378.51 | 53,671 | 4.025 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 55.82 | 3,540 | 3.625 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 8 → 0 | 2 | 217.51 | 31,725 | 4.125 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 8 → 6 | 5 | 466.01 | 55,507 | 3.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 338.99 | 60,594 | 3.725 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 184.63 | 47,282 | 3.900 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 2 → 0 | 1 | 154.67 | 17,373 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 7 → 0 | 2 | 246.90 | 38,131 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 8 → 11 | 5 | 395.88 | 34,672 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 8 → 0 | 2 | 234.59 | 28,891 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 4 → 0 | 1 | 189.06 | 17,816 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 2 → 0 | 1 | 164.53 | 12,646 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 8 → 8 | 5 | 348.92 | 49,546 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 2 | 5 | 355.41 | 35,757 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 3 | 292.98 | 44,644 | — |
