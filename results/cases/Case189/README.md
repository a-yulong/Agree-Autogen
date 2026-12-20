# Case189

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case188/) · [Next](../Case190/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 162.71 | 9,113 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 50.49 | 7,094 | 4.350 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 156.24 | 17,379 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.10 | 9,343 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 157.08 | 18,325 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 165.76 | 45,758 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 165.05 | 8,220 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 136.35 | 9,973 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 136.96 | 10,608 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.79 | 7,081 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 116.73 | 8,058 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 94.91 | 6,103 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.74 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 104.29 | 7,669 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 201.95 | 22,976 | — |
