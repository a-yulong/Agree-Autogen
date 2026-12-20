# Case420

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case419/) · [Next](../Case421/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The doors_process component shall operate under a bounded input condition for D2_dps. The environment shall keep D2_dps greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 207.84 | 14,412 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Pass | 0 → 0 | 0 | 59.18 | 7,054 | 3.900 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 121.87 | 15,400 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 256.49 | 14,430 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 496.48 | 26,657 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 178.48 | 49,822 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 164.27 | 13,392 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 184.00 | 15,410 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 170.49 | 15,764 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 85.56 | 8,053 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 192.48 | 11,874 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 91.42 | 6,463 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 113.50 | 12,142 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 119.64 | 12,927 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 194.55 | 24,734 | — |
