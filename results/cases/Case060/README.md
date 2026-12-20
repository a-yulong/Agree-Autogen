# Case060

[Results](../../README.md) · [Case index](../README.md) · [Previous](../Case059/) · [Next](../Case061/)

[Requirement](requirement.txt) · [Input AADL](input.txt)

> The COM component shall define an internal state variable Mode. The value of Mode shall be calculated based on the control panel signals received on the Panel input port. Under the assumption that the Fail input is False, the component shall guarantee that the CMD output value is strictly equal to the theoretical brake command computed from the current brake mode (Mode) and the pedal pressure value received on the Pedal input port.

Select a configuration to open its output. Errors are shown from the first to the last validation check.

| Configuration | Outcome | Errors | Repairs | Seconds | Tokens | Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen3-Coder · Full (3/3/3)](full.txt) | Failed validation | 14 → 11 | 5 | 515.90 | 126,759 | 3.050 |
| [Qwen3-Coder · Direct](direct.txt) | Failed validation | 14 → 14 | 0 | 115.57 | 7,156 | 4.800 |
| [Codestral-2508 · Full](codestral.txt) | Failed validation | 20 → 67 | 5 | 404.16 | 155,981 | 2.300 |
| [Llama-3.1-70B-Instruct · Full](llama.txt) | Failed validation | 19 → 63 | 5 | 619.40 | 113,074 | 2.175 |
| Gemma-3-27B-IT · Full | Stage error | — | — | 62.04 | 4,080 | 3.025 |
| [GPT-5.4 · Full](gpt.txt) | Failed validation | 11 → 14 | 5 | 1682.25 | 237,396 | 5.000 |
| [Retrieval depth 1/1/1](k1.txt) | Failed validation | 24 → 11 | 5 | 491.87 | 140,236 | — |
| [Retrieval depth 5/5/5](k5.txt) | Failed validation | 24 → 13 | 5 | 492.31 | 125,275 | — |
| [Retrieval depth 7/7/7](k7.txt) | Failed validation | 24 → 13 | 5 | 373.03 | 115,359 | — |
| [Without model analysis](no_model.txt) | Failed validation | 24 → 67 | 5 | 707.73 | 147,439 | — |
| [Without requirement analysis](no_requirement.txt) | Failed validation | 19 → 19 | 5 | 450.37 | 126,084 | — |
| [Without either analysis agent](no_dual.txt) | Failed validation | 23 → 13 | 5 | 471.99 | 115,313 | — |
| [Without retrieval summaries](raw_rag.txt) | Failed validation | 22 → 22 | 5 | 410.95 | 116,143 | — |
| [Without agent strategy guidance](no_guidance.txt) | Failed validation | 21 → 14 | 5 | 320.04 | 57,216 | — |
| [Full AADL context](full_context.txt) | Failed validation | 29 → 13 | 5 | 444.15 | 148,471 | — |
