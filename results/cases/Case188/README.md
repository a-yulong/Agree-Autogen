# Case188

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case187/) · [Next](../Case189/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 242.68 | 8,965 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 163.84 | 7,111 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 163.88 | 17,650 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 174.53 | 9,214 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 168.89 | 18,332 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 170.19 | 45,981 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 135.33 | 8,028 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 155.17 | 10,470 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 142.59 | 10,630 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 89.95 | 7,006 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 143.36 | 7,989 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.07 | 6,060 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 97.10 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 148.08 | 7,592 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 185.88 | 21,435 | — |
