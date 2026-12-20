"""Postposed-condition and action-subject regressions; no relation endpoints inferred."""
import json
import os
from pathlib import Path
import socket
import pytest
from agree_autogen.requirement_frontend import analyze_requirement

ROOT=Path(__file__).resolve().parents[1]
@pytest.fixture(scope="module")
def runs():
    original=socket.socket.connect
    def fail(*args,**kwargs):
        raise AssertionError("No network")
    socket.socket.connect=fail
    try:
        cases=json.loads((ROOT/"tests/fixtures/frontend_v22_development.json").read_text(encoding="utf-8"))
        model=os.environ.get("AGREE_REQUIREMENT_FRONTEND_MODEL",str(ROOT/"models/requirement_frontend"))
        yield {c["id"]:analyze_requirement(c["text"],model,c["visible_value_names"]) for c in cases
               if c["id"] in {"B01","B03","B04"}}
    finally:
        socket.socket.connect=original

def test_postposed_condition_keeps_distinct_holders(runs):
    for key,expected in [("B01",[["the tank pressure"],["the outlet temperature"]]),
                         ("B03",[["sensorReady"],["backupReady"]])]:
        result=runs[key]
        assert set(result)=={"candidates"}
        assert [c["roles"]["state_holder"] for c in result["candidates"] if "state_holder" in c["roles"]]==expected

def test_action_conjunction_keeps_objects_and_subject(runs):
    first,second=runs["B04"]["candidates"]
    assert first["roles"]["subject"]==second["roles"]["subject"]==["The supervisor"]
    assert first["roles"]["object"]==["the inlet valve"]
    assert second["roles"]["object"]==["the drain valve"]
