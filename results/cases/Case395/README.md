# Case395

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case394/) · [Next](../Case396/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Computation_Th component shall bound the Data_Out output at every evaluation step. The Data_Out value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 130.37 | 6,880 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 42.01 | 5,194 | 4.550 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 127.12 | 7,228 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 137.83 | 7,358 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 4 | 237.60 | 28,782 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 143.84 | 10,075 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 107.25 | 6,189 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 106.52 | 8,659 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 111.09 | 9,875 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 96.64 | 6,380 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 101.72 | 6,275 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 92.49 | 5,749 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 93.54 | 4,815 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 91.88 | 5,641 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 130.94 | 14,735 | — |
