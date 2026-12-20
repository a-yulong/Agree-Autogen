# Case064

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case063/) · [Next](../Case065/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Q component shall define the implementation-level data routing and execution constraints for Q.Impl. In the implementation layer, Q.Impl shall route the data flow from Data_Sink to Q_Spg.Data_Sink through P1. The implementation shall use the Sporadic dispatch protocol, execute with a period of 10 Ms, meet a deadline of 10 Ms, and run at priority 1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 19 → 16 | 5 | 349.93 | 52,576 | 4.225 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 46.43 | 1,139 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 8 → 0 | 2 | 186.97 | 21,018 | 4.300 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 6 | 5 | 407.24 | 39,487 | 3.925 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 5 | 483.42 | 37,414 | 4.425 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 1 → 0 | 3 | 462.74 | 57,320 | 4.200 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 22 → 2 | 5 | 377.47 | 42,616 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 15 → 20 | 5 | 362.84 | 57,871 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 6 → 2 | 5 | 316.57 | 44,419 | — |
| [Without model analysis](no_model.txt) | Failed validation | 15 → 2 | 5 | 346.53 | 40,621 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 326.55 | 28,473 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 17 → 2 | 5 | 327.42 | 27,558 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 17 → 20 | 5 | 342.96 | 41,298 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 15 → 19 | 5 | 291.85 | 30,590 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 3 | 256.45 | 29,199 | — |
