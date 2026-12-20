# Case213

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case212/) · [Next](../Case214/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 176.01 | 9,018 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 15 → 15 | 0 | 195.47 | 7,093 | 4.475 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 5 | 377.65 | 48,545 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 185.47 | 9,367 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 216.42 | 18,335 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.88 | 37,605 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 123.33 | 8,114 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 161.81 | 9,675 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 168.81 | 10,484 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 91.03 | 7,191 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 106.64 | 7,811 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 82.17 | 5,871 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 136.98 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 116.37 | 7,614 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 177.48 | 21,559 | — |
