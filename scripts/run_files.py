"""Run AGREE-AutoGen on one requirement and one AADL source file."""

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, Optional


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from agree_autogen.validators import AADLInspectorWrapper, AgreeValidatorWrapper


def _write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")


def _copy_inputs(requirement: Path, aadl: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(requirement, output_dir / "requirement.txt")
    shutil.copyfile(aadl, output_dir / "input.aadl")


def _case_number(requirement: Path, aadl: Path) -> str:
    """Keep benchmark identifiers when processing a named pair of input files."""
    req = re.fullmatch(r"Case([0-9]+)_Req\.txt", requirement.name, re.IGNORECASE)
    model = re.fullmatch(r"Case([0-9]+)_Base\.(?:txt|aadl)", aadl.name, re.IGNORECASE)
    if req and model and int(req[1]) != int(model[1]):
        raise ValueError(f"Case numbers differ in {requirement.name} and {aadl.name}.")
    match = req or model
    return f"{int(match[1]):03d}" if match else "001"


def _check_inputs(requirement: Path, aadl: Path, config: Optional[Path], output_dir: Path) -> Dict[str, Any]:
    errors = []
    if not requirement.is_file():
        errors.append(f"Requirement file not found: {requirement}")
    if not aadl.is_file():
        errors.append(f"AADL file not found: {aadl}")
    if config is not None and not config.is_file():
        errors.append(f"Config file not found: {config}")
    try:
        _case_number(requirement, aadl)
    except ValueError as exc:
        errors.append(str(exc))
    if not errors:
        output_dir.mkdir(parents=True, exist_ok=True)
    return {"ok": not errors, "errors": errors}


def _validator_status(aadl: Path, skip_validation: bool) -> Dict[str, Any]:
    if skip_validation:
        return {"validation_skipped": True, "validation_status": "skipped"}
    aadl_result = AADLInspectorWrapper().validate(str(aadl))
    agree_result = AgreeValidatorWrapper().validate(str(aadl))
    if aadl_result.status == "not_configured" or agree_result.status == "not_configured":
        status = "not_configured"
    elif aadl_result.status == "configured" and agree_result.status == "configured":
        status = "configured"
    else:
        status = "unknown"
    return {
        "validation_skipped": False,
        "validation_status": status,
        "aadl_inspector": aadl_result.__dict__,
        "agree_validator": agree_result.__dict__,
    }


def _dry_run(args) -> int:
    requirement = Path(args.requirement)
    aadl = Path(args.aadl)
    output_dir = Path(args.output_dir)
    config = Path(args.config) if args.config else None
    check = _check_inputs(requirement, aadl, config, output_dir)
    runtime_config = _runtime_config(args, output_dir)
    from agree_autogen.refactor.config import EXPERIMENTS
    exp = EXPERIMENTS[args.setting]
    report = {
        "mode": "dry_run",
        "setting": args.setting,
        "success": check["ok"],
        "errors": check["errors"],
        "requirement": str(requirement),
        "aadl": str(aadl),
        "output_dir": str(output_dir),
        "config": str(config) if config else None,
        "rag_enabled": exp.rag,
        "repair_enabled": exp.repair,
        "requirement_frontend": runtime_config.requirement_frontend,
        "requirement_frontend_model": str(Path(runtime_config.requirement_frontend_model).resolve()),
        "requirement_analyst_max_tokens": runtime_config.requirement_analyst_max_tokens,
        "llm_called": False,
        "external_validators_called": False,
        "knowledge_base_status": _knowledge_base_status(not exp.rag),
        **_validator_status(aadl, args.skip_validation),
    }
    if check["ok"]:
        _copy_inputs(requirement, aadl, output_dir)
    _write_json(output_dir / "dry_run_report.json", report)
    if not check["ok"]:
        print("; ".join(check["errors"]))
        return 2
    print(f"Dry run completed: {output_dir / 'dry_run_report.json'}")
    return 0


def _knowledge_base_status(disable_rag: bool) -> Dict[str, Any]:
    if disable_rag:
        return {"rag_enabled": False, "status": "disabled"}
    candidates = [Path(os.environ.get("AGREE_DOCS_DIR") or REPO_ROOT / "knowledge_base")]
    existing = [str(path) for path in candidates if str(path) and path.exists()]
    return {"rag_enabled": True, "status": "available" if existing else "not_configured", "paths": existing}


def _missing_model_config() -> Optional[str]:
    if not os.environ.get("AGREE_MODEL_API_KEY"):
        return "AGREE_MODEL_API_KEY is not configured. Set it or use --dry-run."
    if not os.environ.get("AGREE_MODEL_BASE_URL"):
        return "AGREE_MODEL_BASE_URL is not configured. Set it or use --dry-run."
    if not os.environ.get("AGREE_MODEL_NAME"):
        return "AGREE_MODEL_NAME is not configured. Set it or use --dry-run."
    return None


def _prepare_temp_case(temp_root: Path, requirement: Path, aadl: Path) -> Path:
    label = f"Case{_case_number(requirement, aadl)}"
    case_dir = temp_root / label
    case_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(aadl, case_dir / f"{label}_Base.aadl")
    shutil.copyfile(requirement, case_dir / f"{label}_Req.txt")
    return case_dir


def _runtime_config(args, output_dir: Path):
    from agree_autogen.refactor.config import RuntimeConfig

    return RuntimeConfig.from_env(
        result_root=str(output_dir),
        docs_dir=os.environ.get("AGREE_DOCS_DIR", str(REPO_ROOT / "knowledge_base")),
        requirement_frontend=args.requirement_frontend,
        requirement_frontend_model=args.requirement_frontend_model,
    )


def _run_pipeline(args) -> int:
    requirement = Path(args.requirement)
    aadl = Path(args.aadl)
    output_dir = Path(args.output_dir)
    config = Path(args.config) if args.config else None
    check = _check_inputs(requirement, aadl, config, output_dir)
    if not check["ok"]:
        report = {"success": False, "errors": check["errors"], "stage": "input_validation"}
        _write_json(output_dir / "report.json", report)
        print("; ".join(check["errors"]))
        return 2

    missing = _missing_model_config()
    if missing:
        _copy_inputs(requirement, aadl, output_dir)
        report = {
            "success": False,
            "stage": "configuration",
            "error": missing,
            "llm_called": False,
            **_validator_status(aadl, args.skip_validation),
        }
        _write_json(output_dir / "report.json", report)
        print(missing)
        return 2

    _copy_inputs(requirement, aadl, output_dir)

    from agree_autogen.case_runner import collect_aadl_models
    from agree_autogen.refactor.config import EXPERIMENTS
    from agree_autogen.refactor.orchestrator import RefactoredAgreeAutogenPipeline

    start_time = time.time()
    original_env = {key: os.environ.get(key) for key in ["AGREE_SOURCE_ROOT", "AGREE_RESULT_ROOT", "AGREE_WORK_MODEL"]}
    try:
        with tempfile.TemporaryDirectory(prefix="agree_autogen_files_") as temp_dir:
            temp_root = Path(temp_dir)
            case_dir = _prepare_temp_case(temp_root, requirement, aadl)
            case_num = _case_number(requirement, aadl)
            os.environ["AGREE_SOURCE_ROOT"] = str(temp_root)
            os.environ["AGREE_RESULT_ROOT"] = str(output_dir)
            setting = args.setting
            config = _runtime_config(args, output_dir)
            aadl_model = aadl.read_text(encoding="utf-8", errors="replace")
            requirement_text = requirement.read_text(encoding="utf-8", errors="replace").strip()
            models = collect_aadl_models(str(case_dir / f"Case{case_num}_Base.aadl"))
            pipeline = RefactoredAgreeAutogenPipeline(config)
            result = pipeline.run_case(
                setting=setting,
                case_num=case_num,
                case_letter="",
                aadl_model=aadl_model,
                requirement_text=requirement_text,
                target_component="",
                references=models.get("references", []),
            )
            output_name = f"Case{case_num}_fixed.txt" if setting == "E1" else f"Case{case_num}_final.aadl"
            final_model = result.get("artifacts", {}).get(output_name, "")
            if final_model:
                final_path = Path(final_model)
                if final_path.exists():
                    shutil.copyfile(final_path, output_dir / "final_output.aadl")
            report = {
                "success": bool(result.get("success")),
                "stage": "pipeline",
                "runtime": time.time() - start_time,
                "case_result": result,
                "setting": setting,
                "rag_enabled": EXPERIMENTS[setting].rag,
                "repair_enabled": EXPERIMENTS[setting].repair,
                "requirement_frontend": config.requirement_frontend,
                "requirement_frontend_model": str(Path(config.requirement_frontend_model).resolve()),
                **_validator_status(aadl, args.skip_validation),
            }
            _write_json(output_dir / "report.json", report)
            print(f"Run completed. Report: {output_dir / 'report.json'}")
            return 0 if report["success"] else 1
    except Exception as exc:
        report = {
            "success": False,
            "stage": "pipeline_exception",
            "error": str(exc),
            "runtime": time.time() - start_time,
            "rag_enabled": EXPERIMENTS[args.setting].rag,
            "repair_enabled": EXPERIMENTS[args.setting].repair,
            **_validator_status(aadl, args.skip_validation),
        }
        _write_json(output_dir / "report.json", report)
        print(f"Pipeline failed: {exc}")
        return 1
    finally:
        for key, value in original_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run AGREE-AutoGen from a natural-language requirement and an AADL architecture file."
    )
    parser.add_argument("--requirement", required=True, help="Requirement text file.")
    parser.add_argument("--aadl", required=True, help="Input AADL architecture file.")
    parser.add_argument("--output-dir", required=True, help="Directory for copied inputs, generated artifacts, and reports.")
    parser.add_argument("--config", default=str(REPO_ROOT / "configs/experiments.yaml"), help="Experiment config file (existence check only; --setting selects E1-E7).")
    parser.add_argument("--requirement-frontend", choices=["dependency", "off"], default=None,
                        help="Local requirement hints: CLI > AGREE_REQUIREMENT_FRONTEND > dependency. off is for local testing.")
    parser.add_argument("--requirement-frontend-model", default=None,
                        help="Local model directory: CLI > AGREE_REQUIREMENT_FRONTEND_MODEL > repository models/requirement_frontend.")
    parser.add_argument("--disable-rag", action="store_true", help="Run without retrieval augmentation or a knowledge-base index.")
    parser.add_argument("--disable-repair", action="store_true", help="Do not run iterative repair when runtime support is available.")
    parser.add_argument("--setting", default="E2", choices=["E1", "E2", "E3", "E4", "E5", "E6", "E7"], help="Experiment setting for the refactored runner.")
    parser.add_argument("--skip-validation", action="store_true", help="Skip validator configuration checks during --dry-run.")
    parser.add_argument("--dry-run", action="store_true", help="Check paths and configuration without calling LLMs or validators.")
    args = parser.parse_args()

    if args.skip_validation and not args.dry_run:
        parser.error("--skip-validation requires --dry-run. Pipeline runs use both validators.")
    if args.disable_repair or args.disable_rag:
        if args.setting != "E2" or (args.disable_repair and args.disable_rag):
            parser.error("Use one setting or one of --disable-repair and --disable-rag.")
        args.setting = "E4" if args.disable_repair else "E3"
    if args.dry_run:
        return _dry_run(args)
    return _run_pipeline(args)


if __name__ == "__main__":
    raise SystemExit(main())
