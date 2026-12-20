# Case211

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case210/) · [Next](../Case212/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 202.68 | 9,085 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 26 → 26 | 0 | 62.92 | 7,185 | 4.800 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 171.89 | 18,417 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 171.94 | 9,298 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 178.98 | 27,740 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 160.16 | 14,151 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 162.27 | 8,170 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 132.54 | 10,308 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 130.30 | 10,932 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 104.31 | 7,117 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 102.73 | 8,044 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.27 | 6,000 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 102.27 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 105.41 | 7,659 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 137.83 | 20,915 | — |
