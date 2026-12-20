# Case436

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case435/) · [Next](../Case437/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The WaterLevelMonitoring component shall bound the WaterAlarm output at every evaluation step. The WaterAlarm value shall be greater than or equal to 0 and less than or equal to 100.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 109.62 | 6,994 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 41.98 | 1,939 | 4.600 |
| [Codestral-2508 · Full](codestral.txt) | Pass | 0 → 0 | 0 | 104.58 | 7,930 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 146.90 | 7,491 | 5.000 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 1 | 228.33 | 13,418 | 5.000 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 154.67 | 45,126 | 4.825 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 133.88 | 6,109 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 104.44 | 8,852 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 120.91 | 9,416 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 86.56 | 6,123 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 97.10 | 6,428 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 93.40 | 5,487 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 83.06 | 5,112 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 97.77 | 5,752 | — |
| [Full AADL context](full_context.txt) | Pass | 0 → 0 | 0 | 109.50 | 10,908 | — |
