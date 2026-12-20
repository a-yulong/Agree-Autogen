# Benchmark inputs

The benchmark contains 459 English requirements paired with 39 distinct main AADL model files. Several cases use the same architecture to specify different components, ports or constraints.

| Cases | Origin | Count |
| --- | --- | ---: |
| [001](benchmark/cases/Case001)–[060](benchmark/cases/Case060) | Requirements adapted from AviationRequirementModeling and AGREE examples | 60 |
| [061](benchmark/cases/Case061)–[132](benchmark/cases/Case132) | Connections and execution properties drawn from AADL implementations | 72 |
| [133](benchmark/cases/Case133)–[459](benchmark/cases/Case459) | Constraints constructed over declared component interfaces | 327 |

## File layout

Each [case directory](benchmark/cases) holds two UTF-8 text files. The numeric identifier pairs the requirement with its model.

```text
Case013/
  Case013_Req.txt
  Case013_Base.txt
```

`_Req.txt` contains the requirement. `_Base.txt` contains AADL source. The main model has no AGREE annex. A case may refer to an interface, an implementation, a connection or an internal quantity defined by the requirement.

## Dependencies

The runner looks up referenced packages in [packages](benchmark/dependencies/packages), [AADLib](benchmark/dependencies/AADLib) and the [validator libraries](../tools/agree-validator/static-libs). To add external packages, set `AGREE_AADL_LIB_DIRS` to a list of directories separated by the platform path separator.

The [benchmark checks](../tests/test_benchmark.py) verify the file pairs, unique requirement texts and component lookup. See the [run command](../README.md#generate-a-contract) for a complete example.
