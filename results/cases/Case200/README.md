# Case200

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case199/) · [Next](../Case201/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall propagate the Boolean control state from engine_running to ecam_info. The ecam_info output shall be true exactly when engine_running is true.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 196.16 | 9,050 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 19 → 19 | 0 | 60.56 | 7,111 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 174.20 | 17,781 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 173.43 | 9,314 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 156.43 | 18,343 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 161.80 | 13,684 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 158.43 | 7,972 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 156.93 | 10,447 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 156.86 | 10,866 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 111.56 | 6,976 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 124.47 | 8,020 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 85.60 | 6,218 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.57 | 6,817 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 100.37 | 7,615 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 170.50 | 21,472 | — |
