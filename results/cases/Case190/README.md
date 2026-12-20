# Case190

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case189/) · [Next](../Case191/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D1_dps. The environment shall keep D1_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 210.74 | 14,310 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 21 → 21 | 0 | 184.48 | 7,057 | 3.925 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 162.81 | 15,448 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 269.90 | 14,513 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 5 | 546.41 | 80,469 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 174.88 | 49,445 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 212.61 | 13,394 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 120.97 | 15,548 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 148.98 | 16,487 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 88.20 | 8,009 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 187.20 | 11,938 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 90.74 | 6,476 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 140.07 | 12,138 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 164.56 | 12,838 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 198.79 | 22,433 | — |
