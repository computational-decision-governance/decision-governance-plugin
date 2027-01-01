#!/usr/bin/env python3
"""Expand a short description of acts into a VDG history intake (vdg-intake/0.2). See reference/coding.md."""
import argparse, json, re, sys

COLUMNS = {"decision", "item", "value", "text", "args", "representative"}


def fail(errors):
    for e in errors:
        print("ERROR:", e, file=sys.stderr)
    sys.exit(1)


def expand(do, where, errors):
    """One entry of `do` becomes a list of (row, carries_status)."""
    if "tag" in do:
        subject, tag = do["tag"]
        return [({"act": "assert", "args": {"predicate": "tag", "tuple": [subject, tag]}}, True)]
    if "attribute" in do:
        subject, name, value, unit = do["attribute"]
        if not isinstance(value, int) or isinstance(value, bool):
            errors.append(f"{where}: attribute value {value!r} must be a whole number")
        ident = f"{subject}-{name}-{re.sub('[^0-9a-z]+', '-', where.lower())}"
        cell = {"state": "entered", "value": {"kind": "integer", "value": str(value), "unit": [[unit, 1]]}}
        # The value is entered in every reading; only making it current is uncertain.
        return [({"act": "record-attribute", "args": {"id": ident, "fields": {"subject": subject, "definition": name, "cell": cell}}}, False),
                ({"act": "set-current-attribute", "args": {"subject": subject, "definition": name, "value": ident}}, True)]
    if "act" in do:
        unknown = set(do) - COLUMNS - {"act"}
        if unknown:
            errors.append(f"{where}: unknown columns {sorted(unknown)}")
        return [(dict(do), True)]
    errors.append(f"{where}: each entry of `do` needs `tag`, `attribute` or `act`")
    return []


def build(spec):
    errors, rows = [], []
    about = {"format": "vdg-intake/0.2", **spec["about"]}
    actors = [{"kind": "person", **a} for a in spec["actors"]]
    known = {a["actor"] for a in actors}
    admin = next((a["actor"] for a in actors if a.get("administrator")), None)
    if not admin:
        errors.append("one actor needs administrator: true")
    for n, row in enumerate(spec.get("setup", []), 1):
        rows.append({"record": f"SETUP-{n:02}", "date": about.get("from"), "actor": admin, "source": "procedure setup", **row})
    offset, uncertain, seen, last = spec.get("utc_offset", ""), 0, set(), {}
    for act in spec["acts"]:
        rec, status, dos = act["record"], act.get("status", "recorded"), act.get("do", [])
        if rec in seen:
            errors.append(f"{rec}: record used twice")
        seen.add(rec)
        if status not in ("recorded", "missing", "ambiguous"):
            errors.append(f"{rec}: unknown status {status}")
        if status != "recorded":
            uncertain += 1
            if len(dos) != 1:
                errors.append(f"{rec}: an uncertain record needs exactly one entry in `do`; split it")
        if act["actor"] not in known:
            errors.append(f"{rec}: actor {act['actor']} is not in actors")
        date, time = act["date"], act.get("time")
        for bound, bad in (("from", lambda b: date < b), ("until", lambda b: date > b)):
            if about.get(bound) and bad(about[bound]):
                errors.append(f"{rec}: {date} is outside the period ({bound} {about[bound]})")
        if last and date < last["date"]:
            errors.append(f"{rec}: acts must be in order of date")
        if time and last.get("date") == date and last.get("time") and time < last["time"]:
            errors.append(f"{rec}: acts of one date must be in order of time")
        last = {"date": date, "time": time or (last.get("time") if last.get("date") == date else None)}
        out = [x for i, d in enumerate(dos) for x in expand(d, f"{rec}-{i + 1}", errors)]
        for i, (row, carries) in enumerate(out):
            name = rec if len(out) == 1 or (status != "recorded" and carries) else f"{rec}-{chr(97 + i) if i < 26 else i}"
            full = {"record": name, "date": date, "actor": act["actor"], "source": act.get("source", rec), **row}
            if time:
                full["time"] = time + offset
            if act.get("source_author"):
                full["source_author"] = act["source_author"]
            if status == "missing" and carries:
                full["status"] = "missing"
            if status == "ambiguous" and carries:
                full.update(status="ambiguous", reading="A")
                rows += [full, {"record": name, "status": "ambiguous", "reading": "B", "act": "none", "source": full["source"]}]
                continue
            rows.append(full)
    if uncertain > 6:
        errors.append(f"{uncertain} uncertain records give {2 ** uncertain} readings; the limit is 64")
    if errors:
        fail(errors)
    return {"format": "vdg-intake/0.2", "about": about, "actors": actors, "acts": rows}, uncertain


def actor_problems(rows, known):
    """Rows that name an actor who is not in the actors sheet. The interpreter would refuse them, or a rule would never fire."""
    out = []
    for r in rows:
        named = [r["actor"]] if r.get("actor") else []
        if r.get("act") in ("grant-authority", "revoke-authority"):
            named.append(r.get("item"))
        bearer = ((r.get("args") or {}).get("fields") or {}).get("bearer") if isinstance(r.get("args"), dict) else None
        if isinstance(bearer, dict) and "actor" in bearer:
            named.append(bearer["actor"])
        out += [f"{r['record']}: names {n}, who is not in actors" for n in named if n not in known]
    return out


def unmatched_constants(rules, rows):
    """Constants in the rules and the norms that no row contains: absent facts, or identifiers that do not match."""
    body = re.sub(r'#.*|"[^"]*"', "", rules)
    found = set()
    for args in re.findall(r"[\w.]+\(([^()]*)\)", body):
        found |= {a.strip() for a in args.split(",") if re.fullmatch(r"[a-z][a-z0-9-]*", a.strip())}
    setup = [r for r in rows if r["record"].startswith("SETUP-")]
    # Norms among the setup rows read facts too, as {"const": name} in the bodies of their rules.
    for r in setup:
        if r.get("act") == "issue-norm":
            found |= set(re.findall(r'"const": "([a-z][a-z0-9-]*)"', json.dumps(r["args"])))
    present = set(re.findall(r'"([^"]*)"', json.dumps([r for r in rows if r not in setup])))
    return sorted(found - present - {"yes", "no", "true", "false"})


def without_comments(rules):
    """The rules file without its comments, which may name the organization. A # inside a quoted string stays."""
    # A string runs to its closing quote; a backslash escapes the character after it.
    parts = re.sub(r'("(?:[^"\\]|\\.)*")|#[^\n]*', lambda m: m.group(1) or "", rules, flags=re.S)
    return "\n".join(line.rstrip() for line in parts.splitlines() if line.strip()) + "\n"


def approvers(rows):
    """Who holds the approves authority on each decision."""
    held = {}
    for r in rows:
        if r.get("act") == "grant-authority" and r.get("value") == "approves":
            held.setdefault(r.get("decision"), []).append(r.get("item"))
    return held


def read_setup(path):
    """Setup rows from a list of intake rows, or from a test history {genesis, attempts}: its acts before the first decision opens."""
    data = json.load(open(path, encoding="utf-8"))
    if isinstance(data, list):
        return data
    if not isinstance(data, dict) or "attempts" not in data:
        fail([f"{path} is neither a list of intake rows nor a history with attempts"])
    rows = []
    for attempt in data["attempts"]:
        if attempt["op"] in ("problem", "open-decision"):
            break
        op, args = attempt["op"], attempt["args"]
        row = {"actor": attempt["actor"], "act": op}
        if op in ("grant-authority", "revoke-authority"):
            row.update(decision=args["decision"], item=args["actor"], value=args["role"])
        elif op == "create-node" and set(args) == {"id", "text"}:
            row.update(act="record-text", item=args["id"], text=args["text"])
        else:
            row["args"] = args
        rows.append(row)
    return rows


def norms(rows):
    """Identifier, first day and bearer of each norm among the setup rows."""
    found = []
    for r in rows:
        if r.get("act") == "issue-norm":
            fields = r["args"]["fields"]
            found.append((r["args"]["id"], str(fields.get("from") or "")[:10], (fields.get("bearer") or {}).get("actor")))
    return found


def norm_problems(rows, about, acts):
    """Norms that the interpreter would refuse or that do not cover the first act."""
    start, first = about.get("from"), min((a["date"] for a in acts), default=None)
    out = []
    for name, begins, _ in norms(rows):
        if begins and start and begins <= start:
            out.append(f"norm {name} begins on {begins}, and about.from is {start}; set about.from at least one day before the norm begins, or the interpreter refuses the norm")
        if begins and first and begins > first:
            out.append(f"norm {name} begins on {begins}, after the first act ({first}); check which version of the procedure applied")
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("evidence")
    p.add_argument("--out", default="intake.json")
    p.add_argument("--rules", help="rules file; lists the names in it that no row contains")
    p.add_argument("--rules-out", help="write the rules file here without its comments, to send to the connector")
    p.add_argument("--setup", help="setup records: a list of intake rows, or a test history of the engagement")
    p.add_argument("--drop-trial", action="store_true", help="leave out records whose name starts with TRIAL")
    a = p.parse_args()
    spec = json.load(open(a.evidence, encoding="utf-8"))
    if a.setup:
        if spec.get("setup"):
            fail(["give the setup records once: with --setup, or under `setup` in the evidence file"])
        spec["setup"] = read_setup(a.setup)
    intake, uncertain = build(spec)
    problems = actor_problems(intake["acts"], {x["actor"] for x in intake["actors"]}) + norm_problems(spec.get("setup", []), spec["about"], spec["acts"])
    if problems:
        fail(problems)
    if a.drop_trial:
        intake["acts"] = [r for r in intake["acts"] if not r["record"].startswith("TRIAL")]
        intake["about"]["subject"] = re.sub(r"[ ,;]*\(?\btrial\b\)?[ ,:;]*", " ", intake["about"].get("subject", ""), flags=re.I).strip()
    names = [f"{name} (binds {bearer})" for name, _, bearer in norms(spec.get("setup", []))]
    if names:
        print("Norms in the setup records:", ", ".join(names))
    else:
        print("WARNING: no norms in the setup records. A rule of the procedure that is held as a norm is not tested, and the checker's answer does not say so.")
    if a.rules:
        rules = open(a.rules, encoding="utf-8").read()
        names = unmatched_constants(rules, intake["acts"])
        idle = [n for n in names if n in {x["actor"] for x in intake["actors"]}]
        if set(names) - set(idle):
            print("In the rules or norms but in no row (absent facts, or identifiers that do not match):", ", ".join(n for n in names if n not in idle))
        if idle:
            print("Actors named in the rules or norms who do nothing in the rows:", ", ".join(idle))
        if a.rules_out:
            open(a.rules_out, "w", encoding="utf-8").write(without_comments(rules))
    elif a.rules_out:
        fail(["--rules-out needs --rules"])
    for decision, who in approvers(intake["acts"]).items():
        if len(who) > 1:
            print(f"NOTE: {', '.join(who)} hold the approves authority on {decision}. A commitment needs a yes from each of them. If the procedure asks for one of them, grant only that one.")
    json.dump(intake, open(a.out, "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
    print(f"{a.out}: {len(intake['acts'])} rows, {uncertain} uncertain records, {2 ** uncertain} readings")
