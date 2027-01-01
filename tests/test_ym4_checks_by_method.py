#!/usr/bin/env python3
"""Who checked which certificate, with which method, in which version, and with what kind of proof.

docs/certificate-atlas/CHECKS-BY-METHOD.hbp has one line per check, with the four slots of the owner's BEHCS-256 tuple: who (D1), method (D2), version (D29),
kind of proof (D11).  This test keeps the lines honest.  Integers only.
  1. The version of a program is measured here from the file; a changed program has to be entered again.
  2. Two programs of one certificate count as two only if they are different: the share of common pieces (runs of 15 words, without names, texts and comments) is at most
     40 percent of the smaller one.  This finds copies.  It does not find one idea written twice from the start.
  3. A reading by an AI is never a human or an external review, the check of the owner and a reading that he reports are not external either, a reading by the author does not count as a second reading, and what the atlas says about
     readers has to agree.
  4. The table in the atlas guide and the sentence on the atlas page about missing second readers are compared with these lines.
  5. Controls: a renamed copy, an old version, an author who counts as second reader, and a check of an unknown certificate are refused.
usage: test_ym4_checks_by_method.py"""
import hashlib
import re
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATLAS = ROOT / "docs" / "certificate-atlas"
WHO = ("AI_AUTHOR", "SECOND_AI", "SECOND_AI_SAME_KIND", "OUTSIDE_AI", "OWNER", "PERSON_REPORTED_BY_OWNER")
KIND = ("PROGRAM", "READING", "MEASUREMENT")
LIMIT = 40
WORD = re.compile(r'''#[^\n]*|[rbfu]{0,2}"""[\s\S]*?"""|[rbfu]{0,2}"(?:\\.|[^"\\\n])*"|[rbfu]{0,2}\'(?:\\.|[^\'\\\n])*\'|[A-Za-z_]\w*|\d+|[^\s\w]''')
LANGUAGE = frozenset("and as assert break class continue def del elif else except finally for from global if import in is lambda not or pass raise return try while with yield".split())


def need(ok, label):
    if not ok:
        raise ValueError(label)


def version(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:16]


def words_of(code):
    """the words of a program: comments and texts left out, names replaced by N, words of the language and numbers kept"""
    out = []
    for w in WORD.findall(code):
        if w[0] == "#" or w[0] in "\"'" or w[-1] in "\"'":
            continue
        out.append("N" if (w[0].isalpha() or w[0] == "_") and w not in LANGUAGE else w)
    return out


def pieces(path):
    """all runs of 15 words of a program"""
    w = words_of(path.read_text(encoding="utf-8"))
    return {" ".join(w[i:i+15]) for i in range(len(w)-14)}


def common(a, b):
    x, y = pieces(a), pieces(b)
    return 100*len(x & y)//max(1, min(len(x), len(y)))


def check(text, scopes, root):
    """{certificate: (different programs, other readers, what the owner read)}, largest common share"""
    rows, most = {}, 0
    for line in text.split("\n"):
        if not line.startswith("CHECK|"):
            continue
        t = dict(x.split("=", 1) for x in line.split("|")[1:])
        need(set(t) >= {"node", "who", "method", "version", "kind", "date", "found"}, "empty slot")
        need(t["node"] in scopes, "unknown certificate "+t["node"])
        need(t["who"] in WHO and t["kind"] in KIND, "who or kind")
        if t["kind"] == "PROGRAM":
            need(version(root.joinpath(t["method"])) == t["version"], "version of "+t["method"])
        need(not (t["kind"] == "READING" and t["who"] == "AI_AUTHOR"), "the author is not a second reader")
        rows.setdefault(t["node"], []).append(t)
    out = {}
    for node, checks in rows.items():
        programs = [root.joinpath(t["method"]) for t in checks if t["kind"] == "PROGRAM"]
        need(len({p for p in programs}) == len(programs), "one program entered twice")
        for i, a in enumerate(programs):
            for b in programs[:i]:
                share = common(a, b) if a.suffix == b.suffix == ".py" else 0
                need(share <= LIMIT, "two programs with the same pieces: %s" % node)
                most = max(most, share)
        readers = {t["who"] for t in checks if t["kind"] == "READING" and t["who"].endswith(("_AI", "_KIND"))}
        read = {t["version"] for t in checks if t["who"] == "OWNER"}
        owner = "" if not read else "yes" if "note" in read else "yes, an earlier version"
        need(("no second reviewer" in scopes[node]) == (not readers), "second reader of "+node)
        out[node] = len(programs), len(readers), owner, any(t["who"] == "PERSON_REPORTED_BY_OWNER" for t in checks)
    return out, most


def table(out, titles):
    """the rows of the table in the atlas guide"""
    words = {0: "**none**", 1: "one AI", 2: "two AIs"}
    reported = "none; a second person's review is reported by the owner"
    return ["| %s | %d | %s | %s | %s |" % (titles[n], out[n][0], words[out[n][1]], out[n][2] or "not recorded", reported if out[n][3] else "none") for n in sorted(out, key=lambda n: int(n.rsplit("-R", 1)[1]))]


def main():
    scopes = {}
    for line in (ATLAS / "ATLAS-INDEX.hbp").read_text(encoding="utf-8").split("\n"):
        if line.startswith("NODE|id="):
            t = dict(x.split("=", 1) for x in line.split("|")[1:] if "=" in x)
            scopes[t["id"]] = t["scope"]
    text = (ATLAS / "CHECKS-BY-METHOD.hbp").read_text(encoding="utf-8")
    out, most = check(text, scopes, ROOT)
    for node, (programs, readers, owner, person) in sorted(out.items()):
        print("CERTIFICATE|%s|different_programs=%d|second_readers_AI=%d|owner_read=%s|person_reported_by_owner=%s|external_review=NONE" % (node, programs, readers, owner.upper().replace(", ", "_").replace(" ", "_") or "NOT_RECORDED", "YES" if person else "NO"))
    print("PROGRAMS|largest_common_share=%d_percent|limit=%d|PASS" % (most, LIMIT))
    known = common(ROOT / "tests" / "review129" / "window129.py", ROOT / "tests" / "review130" / "window130.py")
    need(known > LIMIT, "calibration")
    print("CALIBRATION|window129.py_and_window130.py_are_one_program_with_one_change|common_share=%d_percent|recognised=YES|PASS" % known)
    guide, page = [ATLAS.joinpath(f).read_text(encoding="utf-8") for f in ("README.md", "index.html")]
    number = {n: n.rsplit("-R", 1)[1] for n in out}
    several = [n for n in out if list(number.values()).count(number[n]) > 1]                   # two nodes of one review are named
    rows = table(out, {n: "Review "+number[n]+(" ("+n[4:].rsplit("-R", 1)[0].lower().replace("-", " ")+")" if n in several else "") for n in out})
    need(all(guide.count(x+"\n") == 1 for x in rows), "table in the atlas guide")
    alone = [n.rsplit("-R", 1)[1] for n in sorted(out, key=lambda n: int(n.rsplit("-R", 1)[1])) if not out[n][1]]
    said = "Every one of them has a second AI reader" if not alone else "Review %s has no second reviewer" % alone[0] if len(alone) == 1 else "Reviews %s and %s have no second reviewer" % (", ".join(alone[:-1]), alone[-1])
    need(said in page and (alone or "no second reviewer" not in page.split('id="dec23-box"')[1].split('<div class="records">')[0]), "sentence on the atlas page")
    print("TABLE|rows=%d|guide=EQUAL|page=EQUAL|PASS" % len(rows))
    done = []
    first = [x for x in text.split("\n") if x.startswith("CHECK|") and "|kind=PROGRAM|" in x and ".py|" in x][0]
    t = dict(x.split("=", 1) for x in first.split("|")[1:])
    with tempfile.TemporaryDirectory() as d:
        copy = Path(d) / "copy.py"
        code = ROOT.joinpath(t["method"]).read_text(encoding="utf-8")
        for n in sorted({w for w in re.findall(r"[a-z_]{5,}", code) if w not in LANGUAGE}, key=len, reverse=True)[:5]:
            code = code.replace(n, "other_"+n)
        copy.write_text('"""An own idea."""\nUNUSED = 7\n'+code, encoding="utf-8")
        plants = (("copy", text+"\n"+first.replace("method="+t["method"], "method="+str(copy)).replace("version="+t["version"], "version="+version(copy)), "same pieces"),
                  ("version", text.replace("version="+t["version"], "version="+"0"*16, 1), "version of"),
                  ("author", text+"\n"+first.replace("|kind=PROGRAM|", "|kind=READING|"), "not a second reader"),
                  ("unknown", text+"\n"+first.replace("node="+t["node"], "node=YM4-NOTHING"), "unknown certificate"))
        for name, bad, word in plants:
            try:
                check(bad, scopes, ROOT)
            except ValueError as x:
                need(word in str(x), "control "+name+": "+str(x))
                done.append(name)
    need(len(done) == 4, "controls")
    print("REJECTED|%s|%d/4|PASS" % (",".join(done), len(done)))
    print("STATUS|certificates=%d|AI_readings_are_not_external_reviews|status_promotion=NONE|continuum_mass_gap=OPEN|PASS" % len(out))


if __name__ == "__main__":
    main()
