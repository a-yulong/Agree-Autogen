# Case247

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case246/) · [Next](../Case248/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall derive the Boolean output ecam_info from dps. When dps is greater than 0, ecam_info shall be true; otherwise ecam_info shall be false.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 148.21 | 9,152 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 20 → 20 | 0 | 60.50 | 7,050 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 215.68 | 18,099 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 172.00 | 9,282 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 206.05 | 19,036 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 167.34 | 37,019 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 209.53 | 8,022 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 207.22 | 10,280 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 151.80 | 10,909 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 95.62 | 7,130 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 103.88 | 8,040 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 88.11 | 6,176 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 105.31 | 6,852 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 109.96 | 7,587 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 327.39 | 21,674 | — |
