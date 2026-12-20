# Pipeline architecture

[run_files.py](../scripts/run_files.py) takes a natural-language requirement and the main AADL model. The [orchestrator](../src/agree_autogen/refactor/orchestrator.py) runs five stages in the full configuration, E2.

| Stage | Operation | Output |
| --- | --- | --- |
| 1. Requirement Analysis | Interpret the requirement and AADL source with local dependency hints. | Requirement items with atomic propositions and logical relations |
| 2. Model Analysis | Match component names and aliases in the requirement, then extract the relevant declarations. | Types, implementations, subcomponents, features, connections and properties |
| 3. AGREE Generation | Bind requirement terms to visible identifiers and express each constraint in AGREE. | Candidate AGREE annex |
| 4. Contract Integration | Select the owning declaration and insert or replace its AGREE annex. | Complete AADL model with the contract |
| 5. Validation and Repair | Check the integrated model, plan corrections from diagnostics and validate each edit. | Final model, validation outcome and repair history |

## Component selection and placement

[Requirement analysis](requirement_hybrid.md) starts with the complete requirement. The [name matcher](../src/agree_autogen/case_runner.py) then compares the original text with AADL type and implementation names. It also tests the parts of a qualified name and forms without the `impl` suffix. An explicit subject such as “The PumpCtrl component shall” takes precedence over a port name that also names a component.

The Model Analysis Agent uses this match to select source declarations for extraction. The Contract Integration Agent revisits the requirement with the list of candidate declarations and records the phrase supporting its choice. Its placement plan accounts for the generated clauses and whether their identifiers belong to the component type or an implementation. The editor replaces an existing AGREE block in the selected declaration or inserts the new block before the closing `end`.

## Retrieval and repair

For generation, integration and repair, the [retrieval module](../src/agree_autogen/refactor/rag_bundle.py) ranks entries from the [three knowledge modules](../knowledge_base/README.md). Generation and integration use separate summaries. Repair queries include the validator diagnostics. The repair planner receives syntax and pattern references drawn from the selected entries, along with the relevant source lines and interface declarations.

AADL Inspector and the [standalone AGREE validator](validator_setup.md) check the integrated model. If either reports errors, a planning call identifies the edits and their scope. A second call applies the plan. The pipeline checks the revised model after each edit and stops when validation succeeds or the repair budget is exhausted. The default limit is five rounds.

See the [agent templates](../prompts/README.md), [pipeline settings](../experiments/README.md) and [run output](result_schema.md).
