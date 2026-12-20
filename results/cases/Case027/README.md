# Case027

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case026/) · [Next](../Case028/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The GCAS_singleton component shall maintain a real-valued recursive variable t with an initial value of 0.0 and a step size of 0.1. It shall define the constant minHeightAllowed as 200.0. At the implementation level, the component shall invoke the kinematicLinearization function from the gcas_nodes library, passing t as a parameter, to compute the height variable. The component shall set the output port timeToRecovery to the constant 3.7. The component shall guarantee that when the simulation time t reaches or exceeds 3.7, the computed height shall always be greater than minHeightAllowed, and the current height shall be greater than the previous height to indicate a pull-up trend.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass after repair | 8 → 0 | 1 | 213.33 | 16,195 | 3.350 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 37.80 | 1,347 | 3.450 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 2 | 220.46 | 20,932 | 3.250 |
| Llama-3.1-70B-Instruct · Full | Stage error | — | — | 104.18 | 3,720 | 2.775 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 2 | 289.80 | 25,669 | 3.300 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 265.74 | 15,634 | 2.725 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 6 → 2 | 5 | 356.77 | 34,381 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 1 → 0 | 3 | 255.44 | 30,031 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 8 → 0 | 1 | 173.55 | 20,154 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 116.02 | 7,982 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 27 → 1 | 5 | 451.48 | 41,326 | — |
| [Without either analysis agent](no_dual.txt) | Pass after repair | 28 → 0 | 2 | 214.44 | 20,156 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass after repair | 8 → 0 | 1 | 125.32 | 10,472 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 14 → 2 | 5 | 307.79 | 28,610 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 9 → 0 | 1 | 171.93 | 16,676 | — |
