# Case187

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case186/) · [Next](../Case188/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 201.64 | 9,054 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 16 → 16 | 0 | 66.86 | 7,072 | 4.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 161.93 | 18,027 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 195.66 | 9,319 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 183.90 | 27,557 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.73 | 45,863 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 144.78 | 8,087 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 149.61 | 10,368 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 140.47 | 11,018 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 92.20 | 7,062 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 112.57 | 8,027 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 98.44 | 6,092 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.64 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 200.10 | 7,683 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 252.69 | 21,444 | — |
