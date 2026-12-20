# Pipeline settings

[Experimental results](../results/README.md) · [Case-level CSV files](../results/runs/) · [Generated models](../results/cases/)

Select one setting with `--setting`. The [runner](../scripts/run_files.py) uses E2 by default. Every setting sends the resulting model to the validators.

| Setting | Requirement analysis | Model analysis | Retrieval | Integration | Repair |
| --- | --- | --- | --- | --- | --- |
| E1 | — | — | — | — | — |
| E2 | Yes | Yes | Yes | Yes | Yes |
| E3 | Yes | Yes | — | Yes | Yes |
| E4 | Yes | Yes | Yes | Yes | — |
| E5 | Yes | — | Yes | Yes | Yes |
| E6 | — | Yes | Yes | Yes | Yes |
| E7 | — | — | Yes | Yes | Yes |

E1 asks the model for a complete AADL file in one call. E2–E7 generate a candidate AGREE annex and integrate it into the model. E1, E5 and E7 use local name matching to identify a target component without a model analysis call.

## Retrieval

The default limit is three entries from each of the [three knowledge modules](../knowledge_base/README.md). To request up to five from each module for a single case, run these commands from the repository root after [setup](../README.md).

```powershell
$env:AGREE_RAG_KSYN_COUNT = "5"
$env:AGREE_RAG_KEXP_COUNT = "5"
$env:AGREE_RAG_KDEF_COUNT = "5"
python scripts/run_files.py `
  --requirement data/benchmark/cases/Case001/Case001_Req.txt `
  --aadl data/benchmark/cases/Case001/Case001_Base.txt `
  --output-dir outputs/E2-k5/Case001 `
  --setting E2
```

The variables remain set in that shell. Set each count back to `3` to restore the defaults. With retrieval enabled, `AGREE_RAG_DIGEST=0` skips the summary call and passes the retrieved context through unchanged at that step.

Use a separate output directory for each setting and case. See [report fields](../docs/result_schema.md) for the recorded inputs and outcomes. [settings.yaml](settings.yaml) lists the module switches defined in [config.py](../src/agree_autogen/refactor/config.py).
