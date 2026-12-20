# Case047

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case046/) · [Next](../Case048/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The component A must satisfy the following environmental assumptions and guarantees: Assume that the input signal Input has a value strictly less than 20. Guarantee that the output signal Output has a value less than twice the value of the input signal Input (i.e., Output &lt; 2 * Input).

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 107.26 | 7,537 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 2 → 2 | 0 | 37.24 | 1,214 | 5.000 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 98.89 | 7,851 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 140.18 | 7,709 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 76.28 | 7,057 | 3.200 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 228.92 | 13,581 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 124.71 | 6,634 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 151.66 | 8,760 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 111.67 | 9,123 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 102.95 | 6,326 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 102.87 | 6,440 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 102.68 | 5,364 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 102.38 | 5,244 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 108.01 | 6,261 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 117.74 | 9,693 | — |
