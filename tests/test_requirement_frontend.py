"""Real local parser role checks; synthetic development cases, not accuracy scoring."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import pytest
from agree_autogen import requirement_frontend as frontend
from agree_autogen.requirement_source_map import build_view

ROOT=Path(__file__).resolve().parents[1]
MODEL=os.environ.get("AGREE_REQUIREMENT_FRONTEND_MODEL",str(ROOT/"models/requirement_frontend"))

@pytest.fixture(autouse=True)
def offline(monkeypatch):
    def fail(*args,**kwargs):
        raise AssertionError("Frontend tests forbid network")
    monkeypatch.setattr(socket.socket,"connect",fail)
    monkeypatch.setattr(socket,"create_connection",fail)

@pytest.fixture(scope="module")
def cases():
    new=json.loads((ROOT/"tests/fixtures/frontend_role_examples.json").read_text(encoding="utf-8"))
    old=json.loads((ROOT/"tests/fixtures/frontend_v2_development.json").read_text(encoding="utf-8"))
    return new+[c for c in old if c["id"] in {"C01","C06","C07","C08","DEV05","AP07"}]

@pytest.fixture(scope="module")
def runs(cases):
    return {c["id"]:frontend.analyze_requirement(c["text"],MODEL,c["visible_value_names"]) for c in cases}

def candidate(run,predicate):
    return next(c for c in run["candidates"] if c["predicate"]==predicate)

def test_compact_hints_keep_original_phrases(runs,cases):
    for case in cases:
        result=runs[case["id"]]
        assert set(result)=={"candidates"}
        for c in result["candidates"]:
            assert set(c)<={"predicate","roles","context"}
            assert c["predicate"] in case["text"]
            assert all(phrase in case["text"] for phrases in c["roles"].values() for phrase in phrases)
            assert all(phrase in case["text"] for phrase in c.get("context",[]))

def test_active_passive_and_transfer_objects(runs):
    active=candidate(runs["S01"],"close")
    assert active["roles"]=={"subject":["The controller"],"object":["the inlet valve"]}
    passive=candidate(runs["S02"],"closed")
    assert passive["roles"]=={"passive_subject":["The inlet valve"]}
    assert "by the controller" in passive["context"]
    transfer=candidate(runs["S05"],"forward")
    assert transfer["roles"]["object"]==["the status packet"]
    assert {"to the receiver","via the gateway"}<=set(transfer["context"])

def test_states_comparison_time_and_negation(runs):
    pressure=candidate(runs["S03"],"exceeds")
    assert pressure["roles"]=={"subject":["inlet_pressure"],"object":["41"]}
    assert candidate(runs["S03"],"be")["roles"]=={"state_holder":["ignition_enabled"],"state_or_value":["false"]}
    state=candidate(runs["S04"],"remain")
    assert state["roles"]=={"state_holder":["The alarm"],"state_or_value":["false"]}
    assert "for three cycles" in state["context"]
    assert "During the inspection period" in candidate(runs["S06"],"be")["context"]
    assert candidate(runs["S07"],"is")["roles"]["state_or_value"]==["greater than limit"]
    assert "not" in candidate(runs["S07"],"open")["context"]
    assert not runs["S08"]["candidates"]

def test_distinct_names_and_conjunct_subjects(runs):
    record=candidate(runs["C06"],"record")
    clear=candidate(runs["C06"],"clear")
    assert record["roles"]["object"]==["buffer_A"]
    assert clear["roles"]["object"]==["buffer_B"]
    assert clear["roles"]["subject"]==["The collector"]
    first,second=runs["AP07"]["candidates"]
    assert first["roles"]=={"subject":["channel_A"],"object":["8"]}
    assert second["roles"]=={"subject":["channel_B"],"object":["8"]}

def test_local_negation_and_passive_stay_with_their_predicate(runs):
    assert "not" in candidate(runs["C07"],"open")["context"]
    assert "not" not in candidate(runs["C07"],"illuminate").get("context",[])
    assert candidate(runs["C08"],"forwarded")["roles"]["passive_subject"]==["The status packet"]

def test_directive_and_numeric_complement_are_preserved_without_assume_as_subject(runs):
    r=runs["C01"]
    assert all(c["predicate"].lower()!="assume" for c in r["candidates"])
    assert any(c["roles"].get("state_holder")==["sample_bias"] and
               any("-4.75 kPa" in phrase for phrase in c["roles"].get("state_or_value",[])) for c in r["candidates"])
    assert candidate(runs["DEV05"],"assume")["roles"]["object"]==["control"]

def test_source_map_does_not_match_prefixes_or_merge_repeated_names():
    raw="If limit_A2 equals limit_A, limit_A shall be true."
    view=build_view(raw,["limit_A"])
    mentions=[s for s in view.segments if s["kind"]=="mention"]
    assert len(mentions)==2 and len({s["mention_id"] for s in mentions})==2
    assert view.text.startswith("If limit_A2 equals")
    assert "".join(s["text"] for s in view.segments)==raw
    for s in mentions:
        assert view.source(*s["view_span"])["text"]=="limit_A"

def test_empty_input_and_missing_model_report_clear_errors():
    with pytest.raises(ValueError,match="must not be empty"):
        frontend.analyze_requirement("  ",MODEL)
    with pytest.raises(FileNotFoundError,match="install_requirement_frontend_models.py"):
        frontend.analyze_requirement("The valve opens.","not_a_local_stanza_model")

def test_import_does_not_need_stanza_in_fresh_process():
    code="""import sys
class Block:
 def find_spec(self,name,*args):
  if name=='stanza' or name.startswith('stanza.') or name.startswith('torch'):
   raise ImportError('optional backend blocked')
sys.meta_path.insert(0,Block())
from agree_autogen.requirement_frontend import analyze_requirement
assert 'stanza' not in sys.modules and 'torch' not in sys.modules
try:
 analyze_requirement('The valve opens.')
except RuntimeError as exc:
 assert 'Install the requirement frontend dependencies' in str(exc)
else:
 raise AssertionError('missing dependency must be reported')
"""
    r=subprocess.run([sys.executable,"-B","-c",code],env=dict(os.environ,PYTHONPATH=str(ROOT/"src")),capture_output=True,text=True)
    assert r.returncode==0,r.stderr
