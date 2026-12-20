# Case061

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case060/) · [Next](../Case062/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Q component shall define the implementation-level data routing and execution constraints for Q.Impl. In the implementation layer, Q.Impl shall route the data flow from Data_Sink to Q_Spg.Data_Sink through P1. The implementation shall use the Sporadic dispatch protocol, execute with a period of 10 Ms, meet a deadline of 10 Ms, and run at priority 1.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 19 → 18 | 5 | 389.54 | 55,278 | 3.750 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 44.56 | 1,139 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 3 → 4 | 5 | 290.59 | 36,144 | 3.825 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 6 → 5 | 5 | 389.31 | 40,034 | 3.875 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 2 | 5 | 440.22 | 36,940 | 3.975 |
| [GPT-5.4 · Full](gpt.txt) | Pass after repair | 1 → 0 | 2 | 340.59 | 46,686 | 4.250 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 3 → 2 | 5 | 300.81 | 31,855 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 3 → 2 | 5 | 394.40 | 34,619 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 15 → 20 | 5 | 434.46 | 53,994 | — |
| [Without model analysis](no_model.txt) | Failed validation | 3 → 2 | 5 | 350.22 | 31,243 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 2 → 2 | 5 | 329.65 | 29,157 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 13 → 0 | 3 | 275.02 | 23,620 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 1 → 0 | 5 | 290.50 | 26,881 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 18 → 5 | 5 | 304.15 | 26,319 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 16 → 0 | 3 | 257.44 | 30,245 | — |
