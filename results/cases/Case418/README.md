# Case418

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case417/) · [Next](../Case419/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall assert ecam_info whenever in_flight is true. If in_flight is false, this requirement imposes no additional condition on ecam_info.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 142.34 | 9,104 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 17 → 17 | 0 | 94.94 | 7,071 | 4.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 156.95 | 25,103 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 167.46 | 9,389 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 172.13 | 18,343 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 144.09 | 45,933 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 112.84 | 8,228 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 140.45 | 9,858 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 119.19 | 10,493 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.83 | 7,239 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.80 | 7,827 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 82.71 | 5,884 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 106.48 | 6,917 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 113.73 | 7,612 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 190.48 | 22,886 | — |
