"""Offline tools for StepPrior. Python >=3.10, standard library only."""
from __future__ import annotations
from collections import Counter, defaultdict
from pathlib import Path
from statistics import fmean
import argparse, gzip, hashlib, json, math, re, unicodedata

VERSION = "2.0.0-rc.1"
LABELS = ("not_covering","partial_overlap","full_disclosure")

def require(expr, message):
    if not expr:
        raise ValueError(message)

def digest(path):
    with open(path, "rb") as f:
        h=hashlib.sha256()
        for b in iter(lambda:f.read(1024*1024), b""):
            h.update(b)
    return h.hexdigest()

def lines(file):
    file=Path(file)
    with (gzip.open if file.suffix==".gz" else open)(file,"rt",encoding="utf-8") as f:
        for row in f:
            if row.strip():
                yield json.loads(row)

def unique(data, key):
    out={}
    for x in data:
        require(x[key] not in out, "Duplicate "+key)
        out[x[key]]=x
    return out

def norm(t):
    return " ".join(unicodedata.normalize("NFKC",t).casefold().split())

class StepPrior:
    """Join by ID. Never feed a scoring row to the system under test."""
    def __init__(self, path):
        self.root=Path(path).resolve()
        self.index=json.loads((self.root/"index.json").read_text("utf-8"))
    def rows(self, name, split=None):
        spec=self.index[name]
        require(split is None or split in spec, f"Invalid split for {name}")
        for part in ([split] if split else spec):
            p=(self.root/spec[part]["path"]).resolve()
            require(p.is_relative_to(self.root),"Invalid dataset path")
            yield from lines(p)
    def counts(self):
        return {k:sum(s["rows"] for s in v.values()) for k,v in self.index.items()}
    def verify(self):
        for row in (self.root/"SHA256SUMS").read_text("utf-8").splitlines():
            h,name=row.split("  ",1)
            file=(self.root/name).resolve()
            require(file.is_relative_to(self.root) and digest(file)==h,"Checksum mismatch: "+name)
        for table,parts in self.index.items():
            for sp,spec in parts.items():
                require(sum(1 for _ in self.rows(table,sp))==spec["rows"],f"Row mismatch: {table}/{sp}")
        require(self.counts()["candidates"]==14267 and self.counts()["versions"]==1002933,"Companion inventory")
        dg=unique(self.rows("dispute_index"),"pair_id")
        refs=unique(self.rows("dispute_keys"),"pair_id")
        cg=list(self.rows("claim_groups"))
        require(len(dg)==611 and dg.keys()==refs.keys() and len(cg)==475,"Dispute counts")
        require(Counter(p for x in cg for p in x["pair_ids"])==Counter(dg.keys()),"Group membership")
        require(all(dg[p]["claim_id"]==x["claim_id"] for x in cg for p in x["pair_ids"]),"Claim linkage")
        strict={k for k,x in dg.items() if not x["abstract_only"] and not x["identity_unverified"]
                and x["prior_cutoff_status"]==x["evidence_version_cutoff_status"]=="before"
                and x["prior_version_id"]==x["evidence_version_id"]}
        require(strict=={k for k,x in dg.items()if x["strict"]} and len(strict)==365,"Strict pairs")
        require(Counter(refs[i]["label"]for i in strict)==dict(partial_overlap=336,not_covering=21,full_disclosure=8),"Strict labels")
        require(sum(x["strict_all_partial"] for x in cg)==40,"Audit groups")
        if "quotes" in self.index:
            require(len(list(self.rows("quotes")))==1247 and {q["pair_id"]for q in self.rows("quotes")}==set(dg),"Quote coverage")
            for table in ("disputes","objections"):
                require(unique(self.rows(table),"pair_id").keys()==dg.keys(),"Unaligned input or objection")
            require(len(list(self.rows("elements")))==1875,"Element count")
            require(len({x["probe_id"]for x in self.rows("development_links")})==449,"Development links")
        seen=set()
        for sp,ns,types in [("validation",449,(114,296,153)),("test",2222,(634,1474,747))]:
            s=unique(self.rows("sources",sp),"source_id")
            require(len(s)==ns and not seen.intersection(s),"Overlapping source IDs")
            seen.update(s)
            p=unique(self.rows("probes",sp),"probe_id")
            k=unique(self.rows("probe_keys",sp),"probe_id")
            require(p.keys()==k.keys() and all(set(z)=={"probe_id","problem","method"}for z in p.values()),"Probe inputs")
            require(Counter(x["kind"]for x in k.values())==dict(zip(["composition","trimmed","paraphrase"],types)),"Type counts")
            for a in k.values():
                ids=[a["problem_source_id"],a["method_source_id"]] if a["kind"]=="composition" else [a["source_id"]]
                require(len(set(ids))==len(ids) and all(i in s and s[i]["domain"]==a["domain"] for i in ids),"Source linkage")
                require(a["source_date"]==max(s[i]["source_date"] for i in ids),"Probe date")
            if "abstracts" in self.index:
                ab=unique(self.rows("abstracts",sp),"source_id")
                require(ab.keys()==s.keys() and all(hashlib.sha256(x["abstract"].encode()).hexdigest()==s[i]["abstract_sha256"] for i,x in ab.items()),"Abstract linkage")
                q={(x["probe_id"],x["source_id"],x["part"]) for x in self.rows("role_quotes",sp)}
                require(all((x["probe_id"],x[t+"_source_id"],t) in q for x in k.values() if x["kind"]=="composition"for t in ("problem","method")),"Role quotes")
        return {"version":VERSION,"verified":self.counts(),"strict_pairs":len(strict),"text_layer":"quotes" in self.index}

def bench_predictions(data, answers):
    """Score the strict three-way benchmark. Support flags must come from a separate blind audit."""
    ids={x["pair_id"]for x in data.rows("dispute_index") if x["strict"]}
    refs={x["pair_id"]:x["label"] for x in data.rows("dispute_keys") if x["pair_id"] in ids}
    pred=unique(answers,"pair_id")
    require(pred.keys()==ids, f"Expected exactly {len(ids)} held-out predictions")
    require(all(x.get("label") in LABELS+("invalid",)for x in pred.values()), "Unknown label")
    f1={}
    for label in LABELS:
        tp=sum(refs[k]==pred[k]["label"]==label for k in ids)
        den=sum(x==label for x in refs.values())+sum(x["label"]==label for x in pred.values())
        f1[label]=2*tp/den
    supported=all(type(x.get("verified")) is bool for x in pred.values())
    return dict(n=len(ids),macro_f1=fmean(f1.values()),per_class=f1,invalid=sum(x["label"]=="invalid"for x in pred.values()),
                joint=(fmean(refs[k]==pred[k]["label"] and pred[k]["verified"] for k in ids) if supported else None))

def coverage_scores(data, answers, split="test"):
    """Score paired full-coverage decisions. Unit of averaging is the source paper."""
    gold=list(data.rows("probe_keys",split))
    para={v["source_id"]:v["probe_id"] for v in gold if v["kind"]=="paraphrase"}
    expects={(qid,sid) for sid,qid in para.items()}
    links=defaultdict(list)
    for item in gold:
        if item["kind"]!="composition": continue
        for k in ("problem_source_id","method_source_id"):
            sid=item[k]
            if sid in para:
                expects.add((item["probe_id"],sid))
                links[sid].append(item["probe_id"])
    predictions={}
    for x in answers:
        k=(x["probe_id"],x["source_id"])
        require(k not in predictions and (type(x["full"]) is bool or x["full"] is None),"Invalid coverage case")
        predictions[k]=x["full"]
    require(expects==predictions.keys(),"Missing or unexpected coverage decisions")
    return dict(full=fmean(predictions[q,s] is True for s,q in para.items()),
        matched=fmean(fmean(predictions[para[s],s] is True and predictions[q,s] is False for q in qs)
                      for s,qs in links.items()),sources=len(links),links=sum(map(len,links.values())))

def reference_hits(data, predictions, split="test"):
    """Check top-k sentence IDs against an independently mapped quote-to-sentence reference file."""
    expected={(x["probe_id"],x["assigned_role"]) for x in data.rows("role_coverage",split)}
    scored={}
    for x in predictions:
        pid=(x["probe_id"],x["role"])
        require(pid in expected and pid not in scored,"Invalid role query")
        gold=set(x["reference_ids"])
        require(gold and len(set(x["ranked_ids"]))==len(x["ranked_ids"]),"Bad or missing sentence IDs")
        scored[pid]=[bool(gold.intersection(x["ranked_ids"][:k])) for k in (1,3)]
    require(scored.keys()==expected,"Incomplete role predictions")
    return dict(n=len(scored),hit1=fmean(v[0]for v in scored.values()),hit3=fmean(v[1]for v in scored.values()))

def cli():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path",help="Dataset root containing index.json")
    ap.add_argument("action",choices=("verify","summary","example","disputes","coverage","hits"))
    ap.add_argument("--predictions",type=Path)
    args=ap.parse_args()
    d=StepPrior(args.path)
    if args.action=="summary":out=d.counts()
    elif args.action=="verify":out=d.verify()
    elif args.action=="example":out=next(d.rows("probes","validation"))
    else:
        if not args.predictions:ap.error("Pass --predictions for scoring")
        out={"disputes":bench_predictions,"coverage":coverage_scores,"hits":reference_hits}[args.action](d,lines(args.predictions))
    print(json.dumps(out,indent=2,ensure_ascii=False))
if __name__=="__main__":cli()
