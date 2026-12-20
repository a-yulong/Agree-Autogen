"""Small dependency-supported role hints for the Requirement Analyst."""
from functools import lru_cache
from pathlib import Path
import re
from .requirement_source_map import build_view

DEFAULT_MODEL = "models/requirement_frontend"
ROLES = {"nsubj":"subject","nsubj:pass":"passive_subject","csubj":"clausal_subject",
         "csubj:pass":"passive_clausal_subject","obj":"object","iobj":"indirect_object"}
CLAUSES = {"advcl","ccomp","xcomp","acl","parataxis"}
NEGATIVE = {"not","n't","n’t","never","no","neither","nor"}
CONTEXT_PREPOSITIONS = {"for", "during", "within", "after", "before", "until", "since"}


@lru_cache(maxsize=2)
def _load_parser(model):
    try:
        import stanza
    except ImportError as exc:
        raise RuntimeError("Install the requirement frontend dependencies before enabling dependency mode") from exc
    if stanza.__version__ != "1.11.0":
        raise RuntimeError("requires stanza==1.11.0 with matching pinned models")
    root=Path(model).resolve()
    files={"tokenize":"tokenize/combined.pt","mwt":"mwt/combined.pt","pos":"pos/combined_nocharlm.pt",
           "lemma":"lemma/combined_nocharlm.pt","depparse":"depparse/combined_nocharlm.pt"}
    for relative in ["resources.json"]+["en/"+v for v in files.values()]+["en/pretrain/conll17.pt"]:
        if not (root/relative).is_file():
            raise FileNotFoundError(f"Local model file missing: {root/relative}; run scripts/install_requirement_frontend_models.py first")
    paths={name+"_model_path":str(root/"en"/relative) for name,relative in files.items()}
    paths.update(pos_pretrain_path=str(root/"en/pretrain/conll17.pt"),depparse_pretrain_path=str(root/"en/pretrain/conll17.pt"))
    return stanza.Pipeline("en",dir=str(root),processors="tokenize,mwt,pos,lemma,depparse",package=None,
                           use_gpu=False,download_method=None,verbose=False,**paths)


def analyze_requirement(text: str, model: str = DEFAULT_MODEL, visible_value_names=None):
    """Parse once; supply local predicate/role hints, not complete semantic roles."""
    if not isinstance(text,str):
        raise TypeError("requirement text must be a string")
    if not text.strip():
        raise ValueError("requirement text must not be empty")
    view=build_view(text,visible_value_names)
    doc=_load_parser(str(model))(view.text)
    if not doc.sentences or any(w.head is None or not w.deprel for s in doc.sentences for w in s.words):
        raise RuntimeError("Requirement parser did not return dependency annotations")
    return _extract(doc,view)


def _extract(document,view):
    nodes=[]
    for sentence in document.sentences:
        offset=len(nodes)
        for word in sentence.words:
            a,b=word.start_char,word.end_char
            if a is None or b is None:
                a,b=word.parent.start_char,word.parent.end_char
            source=view.source(a,b)
            nodes.append({"i":offset+word.id-1,"view_text":word.text,"view_span":[a,b],"lemma":word.lemma,
                          "pos":word.upos,"dep":word.deprel,
                          "head":offset+word.head-1 if word.head else offset+word.id-1,
                          "source":source})
    children={t["i"]:[] for t in nodes}
    for t in nodes:
        if t["head"] != t["i"]:
            children[t["head"]].append(t)
    base=lambda t:t["dep"].split(":")[0]
    def span(items):
        items=list(items)
        source=view.source(min(t["view_span"][0] for t in items),max(t["view_span"][1] for t in items))
        return {"text":source["text"],"span":source["span"]}
    def branch(t,prune,skip_nodes=()):
        yield t
        for child in children[t["i"]]:
            if (base(child) not in prune or child["view_text"] in {"-","+","−"}) and child["i"] not in skip_nodes:
                yield from branch(child,prune,skip_nodes)
    directives={t["i"] for t in nodes if t["lemma"]=="assume" and base(t)=="root" and
                any(base(c) in {"ccomp","xcomp"} for c in children[t["i"]]) and
                re.search(r"(?:^|[.!?])\s*$",view.raw[:t["source"]["span"][0]])}
    owners={t["i"]:next((c for c in children[t["i"]] if c["dep"]=="cop"),t) for t in nodes if
            t["i"] not in directives and (not t["source"]["mention_ids"] or any(c["dep"]=="cop" for c in children[t["i"]])) and
            ((t["pos"]=="VERB" and base(t) not in {"aux","amod","compound"}) or any(c["dep"]=="cop" for c in children[t["i"]]))}
    # A copular head may have its subject under a local comparative modifier
    # (e.g. less/advmod -> nsubj), rather than as a direct child. Stay within
    # this predicate's branch; never enter a separate clause or conjunct.
    local={i:list(branch(nodes[i],CLAUSES|{"conj"})) for i in owners}
    subjects={i:[t for t in local[i] if t["dep"] in {"nsubj","nsubj:pass","csubj","csubj:pass"}]
              for i in owners}
    by_owner={}
    for owner in sorted(owners,key=lambda i:owners[i]["i"]):
        t,p=nodes[owner],owners[owner]
        complements=[x for x in children[owner] if base(x)=="xcomp" and
                     x["pos"] in {"ADJ","NOUN","NUM"} and x["i"] not in owners]
        state = p["i"] != owner or (p["lemma"] in {"remain","become","stay"} and complements)
        roles={}
        context=[]
        def add_role(node,role):
            phrase=span(branch(node,CLAUSES|{"conj","cc","punct"}))["text"]
            if state and role in {"subject","clausal_subject"}:
                role="state_holder"
            if phrase not in roles.setdefault(role,[]):
                roles[role].append(phrase)
        def add_context(node):
            context.append(span(branch(node,CLAUSES|{"conj","cc","punct"})))
        # Keep time-like prepositional modifiers separate from a state value.
        # This preserves their wording, without inferring a temporal formula.
        state_nodes=local[owner]+[n for x in complements for n in branch(x,CLAUSES|{"conj"})]
        modifiers={n["i"] for n in state_nodes if state and base(n)=="obl" and
                   any(c["dep"]=="case" and c["lemma"] in CONTEXT_PREPOSITIONS for c in children[n["i"]])}
        for i in sorted(modifiers):
            add_context(nodes[i])
        for child in children[owner]:
            role=ROLES.get(child["dep"])
            if role:
                add_role(child,role)
                for conjunct in children[child["i"]]:
                    if base(conjunct)=="conj" and conjunct["i"] not in owners:
                        add_role(conjunct,role)
            elif base(child)=="obl" or base(child) in {"aux","mark"} or child["view_text"].lower() in NEGATIVE:
                add_context(child)
            elif base(child)=="advmod" and p["i"]==owner:
                add_context(child)
        for subject in subjects[owner]:
            add_role(subject,ROLES[subject["dep"]])
        for child in complements:
            role="state_or_value" if state else "complement"
            roles.setdefault(role,[]).append(span(branch(child,CLAUSES|{"conj","cc","punct"},modifiers))["text"])
        if p["i"] != owner:
            content=[t]
            for child in children[owner]:
                if child["i"] not in modifiers and base(child) not in CLAUSES|{"nsubj","csubj","cop","aux","mark","conj","cc","punct"} and child["view_text"].lower() not in NEGATIVE|{"when","whenever","if","unless"}:
                    content.extend(branch(child,CLAUSES|{"conj","cc","punct","nsubj","csubj"},modifiers))
            content=[c for c in content if c["view_span"][0]>=p["view_span"][1]]
            if content:
                complement=span(content)
                context=[c for c in context if not (complement["span"][0]<=c["span"][0] and c["span"][1]<=complement["span"][1])]
                roles.setdefault("state_or_value",[]).append(complement["text"])
            for conjunct in children[owner]:
                if base(conjunct)=="conj" and conjunct["i"] not in owners:
                    roles.setdefault("state_or_value",[]).append(span(branch(conjunct,CLAUSES|{"conj","cc","punct"}))["text"])
        c={"predicate":span([p])["text"],"roles":roles}
        phrases=list(dict.fromkeys(x["text"] for x in sorted(context,key=lambda x:x["span"])))
        if phrases:
            c["context"]=phrases
        by_owner[owner]=c
    for owner,c in by_owner.items():
        t=nodes[owner]
        if base(t)=="conj" and t["head"] in by_owner and not subjects[owner]:
            # Sharing is allowed only with no intervening nominal subject slot.
            # If a nominal before the predicate has a suspect dependency, keep
            # it unresolved instead of copying the first conjunct's subject.
            cues=[n for n in local[owner] if n["dep"]=="cc" and n["i"]<owners[owner]["i"]]
            boundary=max((n["i"] for n in cues),default=t["head"])
            nominal=[n for n in nodes[boundary+1:owners[owner]["i"]] if n["pos"] in {"NOUN","PROPN","PRON"}]
            if nominal:
                continue
            for role in ("subject","passive_subject"):
                if role in by_owner[t["head"]]["roles"]:
                    c["roles"][role]=list(by_owner[t["head"]]["roles"][role])
    return {"candidates":list(by_owner.values())}
