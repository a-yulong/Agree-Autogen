# Case081

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case080/) · [Next](../Case082/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Consumer component shall execute according to the scheduling and timing constraints defined for Consumer.impl. The implementation shall use the Periodic dispatch protocol, execute with a period of 1000 ms, meet a deadline of 1000 ms, complete compute execution within 0 ms .. 3 ms, and run at priority 101.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 110.37 | 9,231 | 4.675 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 41.81 | 1,502 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 24 → 0 | 5 | 297.71 | 55,637 | 4.175 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 11 → 15 | 5 | 388.37 | 51,579 | 4.150 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 200.55 | 15,112 | 3.675 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 187.47 | 23,445 | 4.950 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 26 → 26 | 5 | 425.97 | 56,827 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 23 → 24 | 5 | 407.16 | 63,094 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 23 → 24 | 5 | 462.48 | 66,413 | — |
| [Without model analysis](no_model.txt) | Failed validation | 20 → 18 | 5 | 478.92 | 55,759 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 24 → 15 | 5 | 392.16 | 52,531 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 18 → 21 | 5 | 386.69 | 45,266 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 25 → 2 | 5 | 294.71 | 34,352 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 24 → 24 | 5 | 284.73 | 34,059 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 108.14 | 10,438 | — |
