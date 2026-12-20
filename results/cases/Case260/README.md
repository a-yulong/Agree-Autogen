# Case260

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case259/) · [Next](../Case261/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 141.00 | 9,106 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 9 → 9 | 0 | 149.21 | 7,110 | 3.275 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 196.33 | 17,821 | 4.275 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 161.64 | 9,230 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 173.11 | 18,316 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 196.20 | 12,655 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 178.31 | 7,898 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 182.39 | 10,537 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 118.41 | 10,508 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 89.12 | 7,402 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 100.24 | 8,160 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 95.76 | 6,111 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 95.26 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.98 | 7,543 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 195.44 | 21,540 | — |
