"""Development regression for local state holders, complements and shared subjects."""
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
    def offline(*args,**kwargs):
        raise AssertionError("No network in local regression")
    socket.socket.connect=offline
    try:
        cases=json.loads((ROOT/"tests/fixtures/frontend_v21_development.json").read_text(encoding="utf-8"))
        model=os.environ.get("AGREE_REQUIREMENT_FRONTEND_MODEL",str(ROOT/"models/requirement_frontend"))
        yield {c["id"]:analyze_requirement(c["text"],model,c["visible_value_names"]) for c in cases
               if c["id"] in {"R04","R05","R06","R07","R09","R11"}}
    finally:
        socket.socket.connect=original

def test_nested_comparative_subject_belongs_to_its_own_predicate(runs):
    a,b,_=runs["R09"]["candidates"]
    assert a["roles"]["state_holder"]==["the inlet pressure"]
    assert b["roles"]["state_holder"]==["the outlet temperature"]
    assert a["roles"]["state_or_value"]==["greater than 27"]
    assert b["roles"]["state_or_value"]==["less than 81"]

def test_subjectless_action_conjunct_shares_subject(runs):
    actions=runs["R07"]["candidates"]
    assert actions[0]["roles"]["subject"]==actions[1]["roles"]["subject"]==["The controller"]
    assert actions[0]["roles"]["object"]==["the inlet valve"]
    assert actions[1]["roles"]["object"]==["the drain valve"]

def test_state_complement_and_duration_are_separate_hints(runs):
    for key,predicate,value,context in [("R04","remain","true","for three cycles"),
        ("R05","remained","false","during the inspection period"),
        ("R11","remain","true","for four seconds")]:
        c=next(c for c in runs[key]["candidates"] if c["predicate"]==predicate)
        assert c["roles"]["state_or_value"]==[value]
        assert context in c["context"]
    becomes=runs["R06"]["candidates"][0]
    assert becomes["roles"]=={"state_holder":["sensorHealthy"],"state_or_value":["true"]}
