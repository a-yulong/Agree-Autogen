# Case040

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case039/) · [Next](../Case041/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The State_Machine component shall define the implementation-level data routing and execution constraints for State_Machine.Impl. In the implementation layer, State_Machine.Impl shall route the signal flow from SSM.State_Out to State_Out through SMToSSM. Additionally, State_Machine.Impl shall use immediate communication timing on connection SMToSSM.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 4 → 15 | 5 | 364.70 | 35,352 | 3.825 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 33.22 | 1,635 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 7 → 15 | 5 | 310.53 | 41,310 | 4.200 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 7 → 15 | 5 | 463.20 | 42,781 | 4.400 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 11 | 5 | 344.23 | 40,354 | 4.275 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 20 | 0 | 204.10 | 11,653 | 4.525 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 7 → 15 | 5 | 367.82 | 32,924 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 7 → 18 | 5 | 422.38 | 43,932 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 7 → 18 | 5 | 355.58 | 48,535 | — |
| [Without model analysis](no_model.txt) | Failed validation | 8 → 19 | 5 | 310.45 | 40,741 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 11 | 0 | 98.81 | 6,042 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 8 → 11 | 5 | 325.57 | 33,421 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 7 → 18 | 5 | 284.70 | 29,707 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 7 → 15 | 5 | 289.37 | 26,158 | — |
| [Full AADL context](full_context.txt) | Failed validation | 6 → 15 | 5 | 356.84 | 39,000 | — |
