# Case048

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case047/) · [Next](../Case049/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The environmental assumption for Component A specifies that the input signal Input must be strictly less than 20. The system guarantee ensures that the output signal Output's value is always less than twice the value of the input signal Input, i.e., Output &lt; 2 * Input.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 0 → 9 | 0 | 114.54 | 7,421 | 5.000 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 4 → 4 | 0 | 36.37 | 1,226 | 4.825 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 0 → 9 | 0 | 102.13 | 7,876 | 5.000 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 0 → 9 | 0 | 128.76 | 7,670 | 5.000 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 164.58 | 7,145 | 2.925 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 0 → 9 | 0 | 194.26 | 10,634 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 0 → 9 | 0 | 108.85 | 6,466 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 0 → 9 | 0 | 108.28 | 8,655 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 0 → 9 | 0 | 110.74 | 8,903 | — |
| [Without model analysis](no_model.txt) | Failed validation | 0 → 9 | 0 | 102.56 | 6,284 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 0 → 9 | 0 | 144.07 | 6,476 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 0 → 9 | 0 | 94.57 | 5,331 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 0 → 9 | 0 | 130.73 | 5,247 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 0 → 9 | 0 | 101.44 | 6,254 | — |
| [Full AADL context](full_context.txt) | Failed validation | 0 → 9 | 0 | 119.10 | 9,596 | — |
