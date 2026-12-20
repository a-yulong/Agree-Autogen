# Case267

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case266/) · [Next](../Case268/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall assert D1_ecam_info whenever D1_in_flight is true. If D1_in_flight is false, this requirement imposes no additional condition on D1_ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 159.78 | 15,116 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 55.89 | 7,038 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 182.57 | 24,569 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 230.04 | 14,473 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 273.16 | 28,102 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 231.56 | 27,144 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 147.16 | 13,421 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 149.50 | 15,112 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 143.20 | 15,823 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 103.49 | 8,294 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 171.32 | 11,882 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.38 | 6,408 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 122.83 | 12,204 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 261.11 | 13,139 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 270.70 | 22,505 | — |
