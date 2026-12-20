# Agent prompts

[PromptLibrary](../src/agree_autogen/refactor/prompting.py) fills each template with the inputs for one model call. The [agent implementations](../src/agree_autogen/refactor/agents.py) supply the system messages and process the responses.

| Template | Task |
| --- | --- |
| [requirement_analyst_hybrid.txt](requirement_analyst_hybrid.txt) | Interpret the requirement, AADL source and local parsing hints as items with atoms and logical relations. |
| [requirement_analyst.txt](requirement_analyst.txt) | Classify requirement items when the local parser is off. |
| [model_analyst.txt](model_analyst.txt) | Extract component declarations, interfaces, connections and properties. |
| [rag_digest.txt](rag_digest.txt) | Summarize the retrieved rules and examples relevant to the current task. |
| [agree_generator.txt](agree_generator.txt) | Express the requirement as an AGREE annex using the target interface. |
| [model_fusion_target.txt](model_fusion_target.txt) | Identify the component and quote the supporting requirement text. |
| [model_fusion_plan.txt](model_fusion_plan.txt) | Choose the owning declaration for each insertion or replacement. |
| [model_fusion.txt](model_fusion.txt) | Return the complete edited model when the source editor cannot apply the plan. |
| [validation_repair_plan.txt](validation_repair_plan.txt) | Locate the errors and plan edits from the two validators’ diagnostics. |
| [validation_repair_execute.txt](validation_repair_execute.txt) | Apply the repair plan within the selected scope. |
| [bare_direct.txt](bare_direct.txt) | Generate the complete model in one call for E1. |

See [pipeline architecture](../docs/architecture.md) for the execution order and [requirement analysis](../docs/requirement_hybrid.md) for the item schema.
