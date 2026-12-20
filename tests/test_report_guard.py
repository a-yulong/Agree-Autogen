"""Check report handling with simulated processes and temporary files."""
import json
import subprocess
from types import SimpleNamespace
from unittest.mock import patch
from pathlib import Path

from agree_autogen import inspector_dialog
from agree_autogen.refactor import validation as val

good_ai = '${sbpText}.text fastinsert end "Model parsed successfully"\nreturn [array get lines]'
bad_ai = 'lappend lines(error) 9\nTextEditor::fastaddText $sbpText "line 9: missing semicolon"'
good_agree = json.dumps({"errors": 0, "infos": 0, "warnings": 0, "issues": []})
bad_agree = json.dumps({"errors": 1, "issues": [{"severity": "error", "issue": "unknown X", "line": 9}]})


def test_validator_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(inspector_dialog, "HAS_WIN32", False)
    folder = tmp_path
    (folder / "out").mkdir()
    fake_inspector = folder / "inspector.exe"
    fake_inspector.touch()
    state = val.PipelineState("001", "", "E2", "", "sample", "package T public end T;")
    config = SimpleNamespace(result_root=folder, aadl_inspector_path=str(fake_inspector),
                             agree_validator_root=folder, java_home=str(folder), osate_home=str(folder),
                             aadl_library_dirs=[])
    runner = val.ValidationRunner(config)
    artifact = folder / "input.aadl"
    artifact.write_text(state.raw_aadl, encoding="utf-8")
    reports = state.report_dir(folder)
    reports.mkdir(parents=True)
    tests = [
        ("both fresh", good_ai, good_agree, 0, 0, "pass"),
        ("stale Inspector, no new file", None, good_agree, 0, 0, "stop"),
        ("empty Inspector file", "   ", good_agree, 0, 0, "stop"),
        ("unrecognized Inspector file", "Demo mode", good_agree, 0, 0, "stop"),
        ("Inspector process failure", good_ai, good_agree, 1, 0, "stop"),
        ("Inspector timeout", "TIMEOUT", good_agree, 0, 0, "stop"),
        ("Inspector diagnostics", bad_ai, good_agree, 1, 0, "diagnostic"),
        ("Inspector error index", "lappend lines(error) 9", good_agree, 0, 0, "diagnostic"),
        ("stale AGREE, no new file", good_ai, None, 0, 0, "stop"),
        ("invalid AGREE JSON", good_ai, "bad", 0, 0, "stop"),
        ("incomplete AGREE JSON", good_ai, "{}", 0, 0, "stop"),
        ("inconsistent AGREE counts", good_ai, '{"errors": 1, "issues": []}', 0, 0, "stop"),
        ("AGREE process failure", good_ai, good_agree, 0, 1, "stop"),
        ("AGREE diagnostics", good_ai, bad_agree, 0, 2, "diagnostic"),
    ]
    for label, ai, agree, ai_code, agree_code, expected in tests:
        (reports / "aadl_inspector_report.txt").write_text(good_ai, encoding="utf-8")
        (reports / "agree_validator_report.json").write_text(good_agree, encoding="utf-8")

        def simulate(cmd, **kwargs):
            is_ai = "--result" in cmd
            text = ai if is_ai else agree
            if text == "TIMEOUT":
                raise subprocess.TimeoutExpired(cmd, 300)
            path = Path(cmd[cmd.index("--result" if is_ai else "--output") + 1])
            if path.exists():
                raise AssertionError("Stale report still present")
            if text is not None:
                path.write_text(text, encoding="utf-8")
            return subprocess.CompletedProcess(cmd, ai_code if is_ai else agree_code, stdout="Model parsed successfully")

        with patch.object(val.subprocess, "run", side_effect=simulate) as call:
            try:
                outcome = runner.validate(state, artifact)
                actual = "pass" if outcome.success else "diagnostic"
            except RuntimeError as exc:
                if "Stale report still present" in str(exc):
                    raise
                actual = "stop"
            if expected != actual:
                raise AssertionError((label, expected, actual))
            if actual == "stop" and "Inspector" in label and call.call_count != 1:
                raise AssertionError("Second validator ran despite an Inspector failure")


def test_only_inspector_license_notice_is_acknowledged(monkeypatch):
    clicks = []
    gui = SimpleNamespace(
        GetClassName=lambda handle: {1: "#32770", 2: "Static", 3: "Button"}[handle],
        IsWindowVisible=lambda handle: True,
        EnumChildWindows=lambda handle, visit, data: [visit(child, data) for child in (2, 3)],
        GetDlgCtrlID=lambda handle: 1,
        PostMessage=lambda *args: clicks.append(args),
    )
    proc = SimpleNamespace(GetWindowThreadProcessId=lambda handle: (5, 42))
    monkeypatch.setattr(inspector_dialog, "win32gui", gui, raising=False)
    monkeypatch.setattr(inspector_dialog, "win32process", proc, raising=False)
    monkeypatch.setattr(inspector_dialog, "win32con", SimpleNamespace(IDOK=1, BM_CLICK=245), raising=False)
    monkeypatch.setattr(inspector_dialog, "_read_control", lambda handle: "Unrelated error")
    inspector_dialog._dismiss(1, 42)
    notice = "License error: Your local license is invalid. AADLInspector will be launched in demo mode"
    monkeypatch.setattr(inspector_dialog, "_read_control", lambda handle: notice)
    inspector_dialog._dismiss(1, 84)
    assert not clicks
    inspector_dialog._dismiss(1, 42)
    assert clicks == [(3, 245, 0, 0)]


def test_wait_for_inspector(monkeypatch):
    process = SimpleNamespace(pid=123, returncode=0, poll=lambda: None)
    attempts = iter([None, "done"])
    notices = []

    def communicate(timeout):
        text = next(attempts)
        if text is None:
            raise subprocess.TimeoutExpired("inspector", timeout)
        process.poll = lambda: 0
        return text, None

    process.communicate = communicate
    from contextlib import nullcontext
    monkeypatch.setattr(inspector_dialog, "HAS_WIN32", True)
    monkeypatch.setattr(inspector_dialog, "_dismiss_notice", notices.append)
    monkeypatch.setattr(subprocess, "Popen", lambda *args, **kwargs: nullcontext(process))
    assert inspector_dialog.run_inspector(["inspector"]).stdout == "done"
    assert notices == [123]
