# Case249

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case248/) · [Next](../Case250/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 136.69 | 8,850 | 4.825 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 61.30 | 7,093 | 4.300 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 270.16 | 32,929 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 190.81 | 9,235 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 200.12 | 18,353 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 169.52 | 17,496 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 141.35 | 7,860 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 145.92 | 9,845 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 166.91 | 10,327 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 100.88 | 7,035 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 133.18 | 7,894 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 102.66 | 5,942 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.06 | 6,755 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 110.96 | 7,634 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 281.89 | 21,511 | — |
