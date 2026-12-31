#!/usr/bin/env python3
"""Evaluation-only record-level maintenance: inspect, select, apply, verify, save-inventory.
Markdown remains authority; the plan contains explicit model decisions, not approvals.
No connector calls, no in-place source writes, no automatic semantic edits.
"""
import argparse
import hashlib
import json
import posixpath
import re
from pathlib import Path, PurePosixPath
from urllib.parse import quote, unquote

# Match scripts/records.py without adding dependencies to the standalone helper.
ID = r"[DR]\d[\w-]*"
HEADING = re.compile(r"^##[ \t]+(" + ID + r")[ \t]*\r?$", re.M)
STATUS = re.compile(r"^(?:Status:|\*\*Status:\*\*|\*\*Status\*\*:)[ \t]*([^\r\n]*)(?=\r?$)", re.M)
ROW = re.compile(r"^\|[ \t]*(" + ID + r")[ \t]*\|[ \t]*([^|\r\n]+?)[ \t]*\|"
                 r"[ \t]*([^|\r\n]+?)[ \t]*\|[ \t]*\[Details\]\(([^)\r\n]+)\)[ \t]*\|[ \t]*\r?$", re.M)
REF = re.compile(r"(?<![\w-])" + ID + r"(?![\w-])")
# Scan candidates independently of the strict parser. Otherwise a malformed
# heading and its matching malformed register row disappear together.
SECTION = re.compile(r"^[ \t]*(?:##(?!#)|#{1,6}(?=[ \t]*[DR]\d))[ \t]*([^\r\n]*)\r?$", re.M | re.I)
LOOKS_LIKE_ID = re.compile(r"^[*_~\x60\[]*[DR](?:\d|[^a-zA-Z]|$)", re.I)
PRESERVED = {"AGENTS.md", ".framework.json"}
EVIDENCE = "evidence/maintenance-inventory.json"  # legacy path, retained
STANDARD_EVIDENCE = "Evidence/maintenance-inventory.json"

def evidence_location(root):
    found = [p for p in Path(root).iterdir() if p.name in ("Evidence", "evidence")]
    require(len(found) <= 1, "ambiguous evidence folder casing")
    if found:
        require(found[0].is_dir() and not found[0].is_symlink(), "unsafe evidence folder")
    return STANDARD_EVIDENCE if found and found[0].name == "Evidence" else EVIDENCE
STATUS_VALUES = {"Proposed", "Agreed", "Confirmed", "Implemented", "Rejected", "Superseded", "Deferred", "Withdrawn"}
STOP = set("about above after again also approved before current decision details existing first framework from have only other owner project record relevant requirements review should status still that their them then these this through under upon using were what when where which while will with within would".split())

def require(ok, msg):
    if not ok: raise ValueError(msg)

def digest(b): return hashlib.sha256(b).hexdigest()
def blob_digest(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def dump(obj): return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n"
def read_json(path): return json.loads(Path(path).read_bytes())
def save(path, data):
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
def valid_path(path):
    p = PurePosixPath(path)
    require(not p.is_absolute() and str(p) == path and ".." not in p.parts and path != ".", "unsafe path: "+path)
    return path
def files(root):
    result = {}
    for p in sorted(Path(root).rglob("*")):
        require(not p.is_symlink(), "symlink not supported "+str(p))
        if p.is_file():
            result[p.relative_to(root).as_posix()] = p.read_bytes()
    return result
def kind(id): return "Decisions" if id.startswith("D") else "Requirements"
def register(id): return kind(id) + "/" + ("Decision Register.md" if id.startswith("D") else "Requirements Register.md")
def words(s):
    return {w[:7] for w in re.findall(r"[a-z]{4,}", s.lower()) if w not in STOP}
def link(src, dest, ident):
    return quote(posixpath.relpath(dest, posixpath.dirname(src) or "."), safe="/.")+"#"+ident.lower()
def mdlink(src, dest, ident): return "["+ident+"]("+link(src,dest,ident)+")"
def resolve(path, target):
    p, _, anchor = unquote(target).partition("#")
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), p)) if p else path, anchor.lower()
def content(raw, path): return raw[path].decode("utf-8")
def separate(source, target):
    src, dst=Path(source).resolve(),Path(target).resolve()
    require(src != dst and src not in dst.parents and dst not in src.parents,"source and output paths must be separate")

def record_sections(doc, path, findings):
    headings = list(SECTION.finditer(doc))
    for i, section in enumerate(headings):
        end = headings[i+1].start() if i+1 < len(headings) else len(doc)
        body = doc[section.start():end]
        m = HEADING.fullmatch(section.group())
        if m:
            yield m[1], section.start(), end, body
        elif LOOKS_LIKE_ID.match(section[1]) or STATUS.search(body):
            findings.append(["unrecognized record heading", section[1].strip(), path])

def register_rows(doc, path, findings):
    for line in doc.splitlines():
        match = ROW.fullmatch(line)
        if match and all(value.strip() for value in match.groups()):
            yield match.groups()
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[0].lower() == "id" or all(re.fullmatch(r":?-+:?", x) for x in cells):
            continue
        if line.lstrip().startswith("|") or (len(cells)>1 and (LOOKS_LIKE_ID.match(cells[0]) or "[Details](" in line)):
            findings.append(["unrecognized register row", cells[0], path])

def catalog(raw):
    records, rows, findings = {}, {}, []
    for path in sorted(raw):
        if not path.endswith(".md") or not path.startswith(("Decisions/","Requirements/")): continue
        doc = content(raw,path)
        if path.endswith(" Register.md"):
            for ident, status, summary, target in register_rows(doc, path, findings):
                if ident in rows: findings.append(["duplicate register",ident,path])
                rows[ident] = {"path":path,"status":status,"summary":summary,"link":target}
            continue
        for ident, start, end, body in record_sections(doc, path, findings):
            labels = STATUS.findall(body)
            status = labels[0].strip() if len(labels)==1 else None
            if len(labels)>1:
                findings.append(["ambiguous status",ident,path])
            elif status and status not in STATUS_VALUES and status != "Open":
                findings.append(["unrecognized status",ident,path,status])
                status = None
            title = re.search(r"^\*\*(.+?)\*\*\s*$",body,re.M)
            if ident in records: findings.append(["duplicate detail",ident,path])
            records[ident] = {"path":path,"status":status or None,
              "title":title.group(1) if title else "", "sha256":digest(body.encode()),
              "references":sorted(set(REF.findall(body))-{ident}),"start":start,"end":end,"body":body}
    for ident in sorted(records.keys() | rows.keys()):
        r, row = records.get(ident), rows.get(ident)
        if r is None: findings.append(["missing detail",ident,row["path"]]); continue
        if row is None: findings.append(["missing register row",ident,r["path"]]); continue
        if r["status"] != row["status"]: findings.append(["status mismatch",ident,r["status"],row["status"]])
        if resolve(row["path"],row["link"]) != (r["path"],ident.lower()): findings.append(["incorrect detail link",ident,row["link"],r["path"]])
        if not r["status"]: findings.append(["missing status",ident,r["path"]])
    return records, rows, findings

def inventory(raw, revision, query="", evidence_path=EVIDENCE):
    require(evidence_path in (EVIDENCE, STANDARD_EVIDENCE), "invalid evidence path")
    records, rows, findings = catalog(raw)
    result = {}
    for ident,r in sorted(records.items()):
        row = rows.get(ident,{})
        result[ident] = {k:r[k] for k in ("path","status","title","sha256","references")}
        if row:
            result[ident]["register_status"] = row["status"]
            result[ident]["summary"] = row["summary"]
        # Contextual signal only; terms may refer to historical or other records.
        signals = sorted(set(re.findall(r"\b(?:supersed\w+|reject\w+|historical|no longer|not selected)\b",r["body"],re.I)))
        if signals: result[ident]["history_signals"] = signals
    # Rank actual records by query/title/body and surface related records. No semantic judgment.
    q = words(query)
    tokens = {i:words(r["body"]) for i,r in records.items()}
    titles = {i:words(r["title"]+" "+rows.get(i,{}).get("summary","")) for i,r in records.items()}
    ranked = sorted(records,key=lambda i:(-(3*len(q & titles[i])+len(q & tokens[i])),i))
    candidates = []
    if q:
        for i in ranked[:12]:
            if not (q & (titles[i]|tokens[i])): continue
            scores = []
            for j in records:
                if i==j: continue
                overlap=tokens[i]&tokens[j]&q
                explicit=j in records[i]["references"] or i in records[j]["references"]
                score=3*len(titles[i]&titles[j])+len(overlap)+3*explicit
                if score: scores.append((score,j,sorted(overlap),explicit))
            related=[{"id":j,"shared_query_terms":w,"explicit_reference":e} for _,j,w,e in sorted(scores,key=lambda x:(-x[0],x[1]))[:5]]
            candidates.append({"id":i,"matched_terms":sorted(q & (titles[i]|tokens[i])),"related":related})
    return {"format":3,"revision":revision,"files":{p:digest(b) for p,b in raw.items()},
            "records":result,"findings":findings,"query":query,"candidates":candidates,
            **({"evidence_path": evidence_path} if evidence_path != EVIDENCE else {})}

def put(raw,path,doc): raw[path]=doc.encode("utf-8")
def catalog_record(raw, ident):
    r, rows, findings = catalog(raw)
    require(ident in r and ident in rows,"record or row absent: "+ident)
    require(not any(f[1]==ident and f[0].startswith(("duplicate","unrecognized")) for f in findings),
            "duplicate or unreadable record or row: "+ident)
    require(r[ident]["status"] is not None, "missing or ambiguous status: "+ident)
    return r[ident],rows[ident]
def replace_exact(doc,old,new):
    require(isinstance(old,str) and bool(old) and isinstance(new,str),"invalid replacement")
    require(doc.count(old)==1,"replacement must match exactly once")
    return doc.replace(old,new,1)
def one_line(s):
    require(isinstance(s,str) and bool(s.strip()) and "\n" not in s and "|" not in s,"invalid register line")
    return s.strip()
def write_row(raw, ident, status, summary, dest):
    require(status in STATUS_VALUES,"unsupported status")
    path=register(ident); doc=content(raw,path)
    existing=[m for m in ROW.finditer(doc) if m.group(1)==ident]
    require(len(existing)<=1,"duplicate row "+ident)
    row=f"| {ident} | {status} | {one_line(summary)} | [Details]({link(path,dest,ident)}) |"
    if existing: 
        m=existing[0]; old=m.group().rstrip("\n"); doc=replace_exact(doc,old,row)
    else: doc=doc.rstrip("\n")+"\n"+row+"\n"
    put(raw,path,doc)
def insert_note(raw,ident,note,summary=None,status=None,prior_status=None):
    r,row=catalog_record(raw,ident)
    body=r["body"]; stat=STATUS.search(body)
    require(stat and "\n## " not in note and note.strip(),"nonempty record note required")
    if status is not None:
        require(status in STATUS_VALUES and prior_status==r["status"],"status change requires exact prior status")
        body=body[:stat.start()]+f"Status: {status}"+body[stat.end():]
        note=f"Prior recorded status: {prior_status}. "+note
    else: status=r["status"]
    body=body.rstrip("\n")+"\n\n"+note.strip()+"\n\n"
    doc=content(raw,r["path"]); put(raw,r["path"],doc[:r["start"]]+body+doc[r["end"]:])
    write_row(raw,ident,status,summary if summary is not None else row["summary"],r["path"])
def apply_plan(raw, inv, plan, evidence_path=EVIDENCE):
    require(evidence_path in (EVIDENCE, STANDARD_EVIDENCE) and inv.get("evidence_path", EVIDENCE)==evidence_path, "evidence location changed")
    require(inv["format"]==3 and plan["revision"]==inv["revision"],"revision mismatch")
    require(plan["inventory_sha256"]==digest(dump(inv)),"inventory fingerprint mismatch")
    require(inv["files"]=={p:digest(b) for p,b in raw.items()},"source bytes changed")
    require(isinstance(plan.get("scope"),list) and plan["scope"],"explicit relevant sources/scope required")
    require(isinstance(plan.get("deferrals"),list),"record deferrals (empty allowed)")
    require(isinstance(plan.get("operations"),list) and plan["operations"],"nonempty operations required")
    raw=dict(raw); original=dict(raw); actions=[]
    for op in plan["operations"]:
        typ=op["op"]; require(op.get("reason") and op.get("authority"),"explicit reason and authority required")
        if typ=="add":
            ident=op["id"]; require(re.fullmatch(ID,ident),"invalid ID")
            rec,rows,findings=catalog(raw)
            require(ident not in rec and ident not in rows and not any(f[1]==ident for f in findings),
                    "ID already exists or needs review")
            dest=valid_path(op["path"])
            require(dest.startswith(kind(ident)+"/") and dest.endswith(".md") and dest!=register(ident) and not dest.endswith(" Register.md"),"invalid subject path")
            title=one_line(op["title"]); status=op["status"]; require(status in STATUS_VALUES,"unsupported status")
            body=op["body"].strip(); require(body and not SECTION.search(body),"body must not contain another record")
            doc=content(raw,dest) if dest in raw else "# "+PurePosixPath(dest).stem+"\n"
            put(raw,dest,doc.rstrip("\n")+"\n\n## "+ident+"\nStatus: "+status+"\n\n**"+title+"**\n\n"+body+"\n")
            write_row(raw,ident,status,op["summary"],dest)
        elif typ=="amend":
            insert_note(raw,op["id"],op["note"],op.get("summary"),op.get("status"),op.get("prior_status"))
        elif typ=="supersede":
            ident,successor=op["id"],op["successor"]
            require(ident != successor,"self supersession")
            r,row=catalog_record(raw,ident); s,_=catalog_record(raw,successor)
            require(s["status"] in {"Agreed","Confirmed","Implemented"},"successor is not recorded as approved")
            scope=one_line(op["scope"]); partial=op["partial"]; require(type(partial)==bool,"partial must be boolean")
            remaining=op.get("retained_scope","").strip()
            require(not partial or remaining,"partial replacement must specify retained scope")
            # Render supplied text as labelled values rather than sentence fragments.
            def sentence(value):
                value = re.sub(r"\.{2,}$", ".", value.strip())
                return value if value.endswith((".", "!", "?")) else value + "."
            note="Replacement decision: "+mdlink(r["path"],s["path"],successor)+"\n\nSuperseded scope: "+sentence(scope)
            if partial: note+="\n\nRetained active scope: "+sentence(remaining)
            note+="\n\nAuthority: "+sentence(op["authority"])
            insert_note(raw,ident,note,op["summary"],None if partial else "Superseded",None if partial else r["status"])
            # Reciprocal links are generated from canonical record locations.
            successor_note="Replacement lineage: "+mdlink(s["path"],r["path"],ident)+"\n\nSuperseded scope: "+sentence(scope)
            if partial: successor_note+="\n\nRetained active scope: "+sentence(remaining)
            insert_note(raw,successor,successor_note)
        elif typ=="replace":
            path=valid_path(op["path"])
            require(path in raw and path not in PRESERVED and path.endswith(".md"),"cannot replace protected/non-source document")
            require(not path.startswith(("Decisions/","Requirements/")),"use record operations for topical records and registers")
            put(raw,path,replace_exact(content(raw,path),op["old"],op["new"]))
        elif typ=="create_note":
            path=valid_path(op["path"])
            require(path not in raw and path not in PRESERVED and path.endswith(".md") and not path.startswith(("Decisions/","Requirements/")),"invalid new note path")
            put(raw,path,op["body"])
        else: raise ValueError("unknown operation "+typ)
        actions.append({k:op[k] for k in ("op","id","successor","path","reason","authority","partial") if k in op}|{"sha256":digest(dump(op))})
    require(all(raw.get(p)==original.get(p) for p in PRESERVED),"binding changed")
    old=catalog(original)[2]; new=catalog(raw)[2]
    require(all(x in old for x in new),"new structural finding(s): "+str([x for x in new if x not in old]))
    require(set(catalog(original)[0])<=set(catalog(raw)[0]),"record lost")
    changed={p:{"before":digest(original[p]) if p in original else None,"after":digest(b)} for p,b in raw.items() if original.get(p)!=b}
    require(changed,"no actual changes")
    return raw,{"format":3,"revision":inv["revision"],"source_inventory_sha256":digest(dump(inv)),
         "plan_sha256":digest(dump(plan)),"scope":plan["scope"],"deferrals":plan["deferrals"],"operations":actions,
         "source_file_count":len(original),"record_count":len(inv["records"]),"candidate_count":len(inv["candidates"]),
         "initial_findings":old,"remaining_findings":new,"changed":changed,
         "save_paths":sorted(set(changed)|{evidence_path}),
         **({"evidence_path": evidence_path} if evidence_path != EVIDENCE else {}),"mechanical":"PASS — exact explicit actions and replay; semantic review and protected save independently required"}
def save_manifest(original, prepared, report):
    # The evidence file is included once. Its own digest is computed from its
    # actual bytes after serialization, never recursively embedded in itself.
    expected_paths = sorted(p for p,b in prepared.items() if original.get(p)!=b)
    require(set(original)<=set(prepared),"unexpected deletion")
    require(expected_paths==report["save_paths"],"save inventory differs from verified prepared changes")
    evidence_path=report.get("evidence_path", EVIDENCE)
    require(evidence_path in (EVIDENCE, STANDARD_EVIDENCE) and evidence_path in expected_paths,"fixed evidence path not changed")
    require(not (set(expected_paths)&PRESERVED),"protected file in save set")
    return {"base_revision":report["revision"],"entries":[{
        "path":p, "before_sha256":digest(original[p]) if p in original else None,
        "before_blob":blob_digest(original[p]) if p in original else None,
        "sha256":digest(prepared[p]),"blob":blob_digest(prepared[p]),"bytes":len(prepared[p])
    } for p in expected_paths]}

def main():
    p=argparse.ArgumentParser(description=__doc__); sp=p.add_subparsers(dest="cmd",required=True)
    for cmd in ("inspect","select","apply","verify","save-inventory"):
        c=sp.add_parser(cmd); c.add_argument("--before",required=True)
        if cmd=="inspect": c.add_argument("--revision",required=True); c.add_argument("--query",default=""); c.add_argument("--inventory",required=True)
        if cmd=="select": c.add_argument("--ids",nargs="+",required=True)
        if cmd in ("apply","verify","save-inventory"):
            c.add_argument("--inventory",required=True); c.add_argument("--plan",required=True); c.add_argument("--after",required=True)
            if cmd=="verify": c.add_argument("--output",required=True)
    a=p.parse_args(); raw=files(a.before); evidence=evidence_location(a.before)
    if a.cmd=="inspect":
        separate(a.before,a.inventory); inv=inventory(raw,a.revision,a.query,evidence); data=dump(inv); save(a.inventory,data)
        decisions = sum(key.startswith("D") for key in inv["records"])
        print(json.dumps({"records":len(inv["records"]),"decisions":decisions,"requirements":len(inv["records"])-decisions,
            "manual_review_required":bool(inv["findings"]),
            "files":len(raw),"inventory_bytes":len(data),"sha256":digest(data),"findings":inv["findings"],
            "status_review_hints":[{"id":i,"status":r["status"],"signals":r["history_signals"]} for i,r in inv["records"].items() if r["status"]=="Proposed" and r.get("history_signals")],
            "candidates":[{"id":c["id"],"title":inv["records"][c["id"]]["title"],"status":inv["records"][c["id"]]["status"],"related":[r["id"] for r in c["related"]]} for c in inv["candidates"]]},ensure_ascii=False,indent=2))
    elif a.cmd=="select":
        records,rows,_=catalog(raw)
        for ident in a.ids:
            require(ident in records,"record not present: "+ident)
            r=records[ident]; print(r["path"]+"\n"+str(rows.get(ident))+"\n"+r["body"])
    else:
        inv=read_json(a.inventory); plan=read_json(a.plan)
        separate(a.before,a.after)
        expected,report=apply_plan(raw,inv,plan,evidence)
        if a.cmd=="apply":
            require(not files(a.after),"prepared directory must be empty")
            for path,b in expected.items(): save(Path(a.after)/path,b)
            print(json.dumps({"applied":len(report["operations"]),"changed":report["changed"]},indent=2))
        elif a.cmd=="verify":
            observed=files(a.after); require(observed==expected,"prepared output differs from deterministic replay")
            separate(a.before,a.output)
            evidence_path=Path(a.after)/evidence
            require(Path(a.output).resolve()==evidence_path.resolve(),"evidence must use fixed prepared path "+evidence)
            data=dump(report); expected[evidence]=data
            manifest=save_manifest(raw,expected,report)
            save(evidence_path,data)
            print(json.dumps({"verification":"PASS","operations":len(report["operations"]),"changed":len(report["changed"]),"evidence_bytes":len(data),"sha256":digest(data),"save_inventory":manifest},indent=2))
        else:
            expected[evidence]=dump(report)
            require(files(a.after)==expected,"verified prepared output or evidence changed")
            print(json.dumps(save_manifest(raw,expected,report),indent=2))
if __name__=="__main__":
    try: main()
    except (ValueError,KeyError,OSError,UnicodeError) as e: raise SystemExit("ERROR: "+str(e))
