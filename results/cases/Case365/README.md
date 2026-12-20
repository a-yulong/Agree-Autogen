# Case365

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case364/) · [Next](../Case366/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The RecepteurCde_PilotageServo component shall bound the Cde_AileronL_Output output at every evaluation step. The Cde_AileronL_Output value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 153.16 | 12,741 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 3 → 3 | 0 | 57.11 | 7,467 | 4.725 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 1 → 1 | 5 | 277.53 | 50,773 | 4.550 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 186.52 | 12,841 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 208.25 | 23,319 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 168.63 | 48,329 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 152.85 | 11,725 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 148.45 | 13,888 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 155.34 | 15,042 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 89.46 | 8,450 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 113.95 | 10,136 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 97.02 | 6,779 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 145.91 | 10,376 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 138.65 | 10,893 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 137.67 | 20,302 | — |
