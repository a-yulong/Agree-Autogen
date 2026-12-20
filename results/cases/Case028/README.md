# Case028

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case027/) · [Next](../Case029/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_singleton component shall maintain a real-valued recursive variable t with an initial value of 0.0 and a step size of 0.1. It shall define the constant minHeightAllowed as 200.0. At the implementation level, the component shall invoke the kinematicLinearization function from the gcas_nodes library, passing t as a parameter, to compute the height variable height, and shall set the output port timeToRecovery to the constant 3.7. The component shall guarantee that when the simulation time t reaches or exceeds the recovery time, the computed height value must always be greater than minHeightAllowed, and the current height value must be greater than the previous height value to indicate a pull-up trend.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 240.87 | 15,992 | 3.350 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 34.36 | 1,176 | 3.225 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 256.05 | 29,491 | 2.625 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 46.32 | 3,633 | 2.775 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 59.98 | 4,258 | 2.775 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 230.87 | 13,735 | 3.350 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 23 → 2 | 5 | 342.44 | 38,710 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 14 → 0 | 1 | 170.79 | 18,698 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 155.42 | 19,993 | — |
| [Without model analysis](no_model.txt) | Pass after repair | 25 → 0 | 4 | 289.65 | 35,534 | — |
| [Without requirement analysis](no_requirement.txt) | Pass after repair | 25 → 0 | 3 | 255.37 | 28,663 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 26 → 0 | 2 | 200.58 | 22,784 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 14 → 0 | 2 | 202.69 | 16,627 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass after repair | 14 → 0 | 1 | 143.33 | 11,645 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 14 → 0 | 2 | 228.82 | 23,956 | — |
