# Case063

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case062/) · [Next](../Case064/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Q component shall define the implementation-level data routing and execution constraints for Q.Impl. In the implementation layer, Q.Impl shall route the data flow from Data_Sink to Q_Spg.Data_Sink through P1. The implementation shall use the Sporadic dispatch protocol, execute with a period of 10 Ms, meet a deadline of 10 Ms, and run at priority 1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 19 → 3 | 5 | 355.34 | 58,792 | 3.775 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 40.91 | 1,139 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 4 | 5 | 292.41 | 37,008 | 3.800 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 8 | 5 | 406.10 | 41,328 | 4.050 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 375.09 | 26,569 | 4.300 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 2 | 0 | 251.98 | 14,897 | 4.800 |
| [Retrieval depth 1/1/1](k1.txt) | Pass after repair | 9 → 0 | 3 | 272.85 | 26,414 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 15 → 16 | 5 | 334.54 | 54,907 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 4 → 3 | 5 | 384.63 | 38,039 | — |
| [Without model analysis](no_model.txt) | Failed validation | 15 → 2 | 5 | 377.62 | 43,304 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 6 → 0 | 3 | 238.83 | 22,021 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 13 → 2 | 5 | 341.03 | 30,645 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 15 → 16 | 5 | 339.05 | 38,566 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 10 → 3 | 5 | 322.43 | 23,581 | — |
| [Full AADL context](full_context.txt) | Failed validation | 25 → 2 | 5 | 374.58 | 40,460 | — |
