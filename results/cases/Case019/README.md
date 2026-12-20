# Case019

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case018/) · [Next](../Case020/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_Recovery component shall define an altitude variable and invoke the gcasDynamics3 function for recursive computation. The component shall assume that the initial time timeRangeInitial and the final time timeRangeFinal are within the range [0.0, 10.0]. Under the assumption that the initial flight speed is 150.0 feet/second and the recovery time exceeds the threshold of 8.9 seconds, the component shall guarantee that the computed altitude altitude after recovery is greater than 0.0 to prevent ground impact.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 168.70 | 8,944 | 3.575 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 52.63 | 4,162 | 3.300 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 1 | 162.37 | 16,294 | 3.950 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass | 0 → 0 | 0 | 169.29 | 9,392 | 3.450 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Failed validation | 1 → 1 | 5 | 352.04 | 44,942 | 3.525 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 368.53 | 24,224 | 3.950 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 136.05 | 8,065 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass | 0 → 0 | 0 | 128.20 | 10,374 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass | 0 → 0 | 0 | 111.63 | 10,923 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 21 → 0 | 2 | 211.11 | 28,192 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 115.75 | 7,152 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 10 → 0 | 1 | 149.47 | 14,986 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 14 → 0 | 1 | 130.69 | 13,361 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 101.03 | 7,273 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 17 → 0 | 1 | 188.44 | 29,364 | — |
