# Case154

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case153/) · [Next](../Case155/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The thr_mgmt component shall bound the angle output at every evaluation step. The angle value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 128.84 | 7,840 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 13 → 13 | 0 | 47.32 | 3,435 | 3.950 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 153.09 | 15,512 | 5.000 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 67.65 | 3,987 | 3.025 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 320.92 | 48,251 | 4.525 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 159.24 | 45,083 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 107.52 | 6,866 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 112.33 | 9,129 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 144.40 | 10,330 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 110.41 | 6,530 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 109.58 | 6,996 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 100.05 | 5,741 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 91.16 | 5,729 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 106.67 | 6,423 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 128.59 | 13,746 | — |
