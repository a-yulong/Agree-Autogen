# Case016

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case015/) · [Next](../Case017/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The Aviate_Decider component shall maintain an internal variable numberServicesTrue that counts the total number of currently active service requests. The component shall implement dynamicDecide logic such that when the GCAS estimated time of impact (inpGCASImpact) is greater than the ACAS estimated time of impact (inpACASImpact) and the sum of their recovery times (inpGCASRecovery + inpACASRecovery) ensures no secondary collision occurs, the decision shall be ACAS; otherwise, the decision shall be GCAS. The final output outDec shall use the dynamic decision result when the value of numberServicesTrue is greater than or equal to 2; otherwise, outDec shall fall back to a static priority-based decision.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Pass | 0 → 0 | 0 | 156.99 | 10,326 | 3.700 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 1 → 1 | 0 | 93.08 | 4,216 | 3.375 |
| [Codestral-2508 · Full](codestral.txt) | Pass after repair | 1 → 0 | 3 | 260.90 | 38,213 | 3.425 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Pass after repair | 16 → 0 | 1 | 261.57 | 22,366 | 2.950 |
| [Gemma-3-27B-IT · Full](gemma.txt) | Pass after repair | 1 → 0 | 3 | 260.88 | 39,680 | 3.425 |
| [GPT-5.4 · Full](gpt.txt) | Pass | 0 → 0 | 0 | 657.29 | 31,954 | 3.975 |
| [Retrieval depth 1/1/1](k1.txt) | Pass | 0 → 0 | 0 | 146.00 | 9,744 | — |
| [Retrieval depth 5/5/5](k5.txt) | Pass after repair | 2 → 0 | 1 | 186.83 | 22,658 | — |
| [Retrieval depth 7/7/7](k7.txt) | Pass after repair | 15 → 0 | 1 | 180.59 | 25,158 | — |
| [Without model analysis](no_model.txt) | Pass | 0 → 0 | 0 | 189.37 | 9,102 | — |
| [Without requirement analysis](no_requirement.txt) | Pass | 0 → 0 | 0 | 128.46 | 8,127 | — |
| [Without either analysis agent](no_dual.txt) | Pass | 0 → 0 | 0 | 125.60 | 6,961 | — |
| [Without retrieval summaries](raw_rag.txt) | Pass | 0 → 0 | 0 | 110.82 | 7,491 | — |
| [Without agent strategy guidance](no_guidance.txt) | Pass | 0 → 0 | 0 | 113.80 | 8,705 | — |
| [Full AADL context](full_context.txt) | Pass after repair | 2 → 0 | 1 | 259.89 | 28,846 | — |
