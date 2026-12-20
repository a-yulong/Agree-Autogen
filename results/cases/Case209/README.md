# Case209

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case208/) · [Next](../Case210/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The door_handler component shall operate under a bounded input condition for dps. The environment shall keep dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 152.33 | 9,147 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 61.83 | 7,107 | 3.725 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 119.71 | 9,835 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 208.77 | 9,403 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 212.60 | 18,209 | 4.900 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 146.21 | 13,632 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 205.25 | 8,090 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 159.33 | 10,356 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 119.33 | 10,571 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 99.46 | 7,080 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 115.61 | 8,031 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 87.47 | 6,011 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 99.95 | 6,864 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 117.86 | 7,651 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 294.16 | 21,674 | — |
