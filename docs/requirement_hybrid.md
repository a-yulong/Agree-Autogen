# Requirement analysis

The Requirement Analysis Agent sends the complete requirement, the main AADL source and [local parsing hints](requirement_frontend.md) to the language model in one call. It asks the model to identify atomic propositions and describe how they combine. The [file runner](../scripts/run_files.py) leaves component matching to the Model Analysis Agent. Callers of `run_case` can supply a known target to include its interface in the requirement prompt.

## Conditional requirements

Consider “If inlet_pressure exceeds 41, ignition_enabled shall be false.” The condition and its required response form one guarantee. The [default prompt](../prompts/requirement_analyst_hybrid.txt) represents that relationship within a single item.

```json
{
  "id": "R1",
  "kind": "behavior_relation",
  "intent": "guarantee",
  "text": "If inlet_pressure exceeds 41, ignition_enabled shall be false.",
  "evidence": ["inlet_pressure", "ignition_enabled"],
  "atoms": [
    {"id": "a1", "text": "inlet_pressure exceeds 41"},
    {"id": "a2", "text": "ignition_enabled is false"}
  ],
  "logic": {"op": "implies", "args": [{"atom": "a1"}, {"atom": "a2"}]}
}
```

The `intent` field applies to the entire item. An explicit constraint on the environment takes `assume`. The `evidence` field lists identifiers supported by the requirement and model. The text retains timing, actions and unresolved references, including cases where `logic` is null.

The agent writes normalized items to `requirement_analysis.json` and `requirement_analyst_classified_items.json`. Generation and repair receive the item text, intent, atoms and logic together. The generation query uses `id`, `text`, `kind`, `intent` and `evidence`.

## Configuration

| Option | Environment variable | Default |
| --- | --- | --- |
| `--requirement-frontend` | `AGREE_REQUIREMENT_FRONTEND` | `dependency` |
| `--requirement-frontend-model` | `AGREE_REQUIREMENT_FRONTEND_MODEL` | `models/requirement_frontend` under the repository root |
| Output token budget with parsing enabled | `AGREE_REQUIREMENT_ANALYST_MAX_TOKENS` | 2,400 |

Command-line options take precedence over environment variables. Relative paths supplied by the caller resolve from the working directory. With `--requirement-frontend off`, the agent uses the [template without parsing hints](../prompts/requirement_analyst.txt) and a 1,200-token budget. [E1, E6 and E7](../experiments/README.md) omit requirement analysis entirely.

## Inspect the data flow

```powershell
python scripts/demo_requirement_hybrid.py --output outputs/hybrid-demo
```

The [offline demonstration](../scripts/demo_requirement_hybrid.py) runs the local parser and supplies the agents with [prewritten model responses](../tests/fixtures/hybrid_example.json). Open `outputs/hybrid-demo/trace.json` to follow the requirement through the generation and repair prompts.
