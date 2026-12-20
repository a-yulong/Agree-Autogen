# Case062

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case061/) · [Next](../Case063/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Q component shall define the implementation-level data routing and execution constraints for Q.Impl. In the implementation layer, Q.Impl shall route the data flow from Data_Sink to Q_Spg.Data_Sink through P1. The implementation shall use the Sporadic dispatch protocol, execute with a period of 10 Ms, meet a deadline of 10 Ms, and run at priority 1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 17 → 2 | 5 | 349.40 | 41,596 | 4.950 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 35.94 | 1,139 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 2 → 3 | 5 | 288.36 | 35,836 | 4.375 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 5 | 5 | 406.05 | 37,982 | 3.275 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 75.64 | 4,024 | 3.250 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 2 → 0 | 2 | 416.12 | 35,171 | 4.650 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 22 → 6 | 5 | 425.34 | 43,300 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 19 → 16 | 5 | 340.72 | 56,013 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 1 → 2 | 4 | 300.52 | 32,007 | — |
| [Without model analysis](no_model.txt) | Failed validation | 17 → 2 | 5 | 409.13 | 37,343 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 6 → 2 | 5 | 338.32 | 29,276 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 13 → 2 | 5 | 360.74 | 30,176 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 17 → 16 | 5 | 323.90 | 39,891 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 17 → 19 | 5 | 320.34 | 30,221 | — |
| [Full AADL context](full_context.txt) | Failed validation | 20 → 20 | 5 | 447.95 | 56,186 | — |
