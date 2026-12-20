# Case109

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case108/) · [Next](../Case110/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The acc2_dataOutput component shall define the implementation-level signal routing for acc2_dataOutput.impl. In the implementation layer, acc2_dataOutput.impl shall route data flow from spg.acc2DataOut to acc2out through C1 and control signal from acc2_command_in to spg.event_in through C2.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 186.73 | 21,181 | 3.950 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 51.15 | 7,800 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 6 → 6 | 5 | 368.28 | 51,622 | 4.850 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 163.30 | 9,006 | 3.775 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 51.48 | 4,821 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 240.82 | 29,055 | 4.250 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 39 → 0 | 1 | 175.19 | 26,842 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 8 → 0 | 1 | 163.45 | 18,780 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 2 | 239.61 | 27,792 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 7 → 0 | 1 | 150.23 | 16,756 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 8 → 0 | 1 | 164.44 | 15,928 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 7 → 2 | 5 | 316.64 | 47,744 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 125.32 | 13,082 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 8 → 8 | 5 | 289.13 | 36,432 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 8 → 0 | 4 | 437.04 | 94,384 | — |
