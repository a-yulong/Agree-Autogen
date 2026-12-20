# Case223

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case222/) · [Next](../Case224/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 154.75 | 9,147 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 11 → 11 | 0 | 114.94 | 7,104 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 241.64 | 26,047 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 241.59 | 9,338 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 261.14 | 27,713 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 155.32 | 45,814 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 138.80 | 8,123 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 133.31 | 10,306 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 118.41 | 10,976 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 89.39 | 7,083 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.03 | 8,112 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 99.37 | 6,023 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 98.93 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 102.04 | 7,686 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 194.55 | 21,570 | — |
