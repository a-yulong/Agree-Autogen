# Local requirement parsing

[analyze_requirement](../src/agree_autogen/requirement_frontend.py) runs Stanza once on the English requirement. It groups each predicate with phrases from its dependency tree and keeps modifiers such as negation, modal verbs and time expressions. The [Requirement Analysis Agent](requirement_hybrid.md) interprets these phrases in the context of the complete requirement and AADL source.

## Setup

Follow the [installation instructions](../README.md) for Python 3.12 on Windows x64. The [dependency lock](../requirements-frontend-win-py312.lock) pins Stanza 1.11.0 and the CPU build of PyTorch. The [installer](../scripts/install_requirement_frontend_models.py) verifies six English model files against the [SHA-256 manifest](../configs/requirement_frontend_models.json). By default it places them under `models/requirement_frontend` in the repository. Use `--from-local` to copy an existing model directory.

To inspect the parser output for the supplied examples, run the following command from the repository root.

```powershell
python scripts/demo_requirement_frontend.py --output outputs/frontend-demo.json
```

## Python interface

```python
from agree_autogen.refactor.config import RuntimeConfig
from agree_autogen.requirement_frontend import analyze_requirement

config = RuntimeConfig.from_env()
hints = analyze_requirement(
    "If inlet_pressure exceeds 41, ignition_enabled shall be false.",
    model=config.requirement_frontend_model,
    visible_value_names=["inlet_pressure", "ignition_enabled"],
)
```

The result is a dictionary with a single `candidates` list. Each candidate contains a `predicate`, a `roles` dictionary of phrase lists and, when present, a `context` list. In [example S05](../tests/fixtures/frontend_role_examples.json), the object of “forward” is “the status packet”. The phrases “to the receiver” and “via the gateway” stay in `context`.

Grammatical roles include `subject`, `passive_subject`, `object` and `indirect_object`. For a state such as “the alarm shall remain false for three cycles”, the parser separates the `state_holder` (“the alarm”) and `state_or_value` (“false”) from the duration.

When `visible_value_names` is supplied, the [source map](../src/agree_autogen/requirement_source_map.py) temporarily substitutes a noun phrase for identifiers such as `inlet_pressure`. It tracks each occurrence separately and restores the original spelling in the extracted phrases. Ordinary lowercase words retain their spelling throughout parsing.

The use of grammatical roles to guide requirement interpretation draws on [CoT-TL, Sections IV-A, IV-B and V-A](https://arxiv.org/abs/2410.16207). See the [Stanza, model and dependency notices](third_party/requirement_frontend/NOTICE.md) for attribution and licenses.
