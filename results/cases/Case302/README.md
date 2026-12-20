# Case302

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case301/) · [Next](../Case303/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Nav_Stab_Control_Proc component shall operate under a bounded input condition for P_Input. The environment shall keep P_Input greater than or equal to 0.0 and less than or equal to 100.0.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 161.91 | 12,207 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 96.33 | 7,443 | 4.775 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 187.39 | 24,882 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 174.90 | 12,369 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 572.10 | 61,240 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 194.41 | 48,376 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 137.85 | 11,056 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 172.91 | 13,442 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 165.42 | 14,099 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 101.18 | 8,573 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 169.66 | 9,793 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 83.99 | 6,698 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 142.52 | 9,964 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 125.07 | 12,069 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 238.14 | 20,694 | — |
