#!/usr/bin/env python3
"""Style fingerprint of plain text (one paragraph per line). Standard library only.
usage: stylometry.py FILE            print metrics as JSON
       stylometry.py FILE TARGET     compare against a saved metrics JSON"""
import json, re, statistics as st, sys
from collections import Counter

ABBR = re.compile(r"\b(Mr|Mrs|Ms|Dr|St|Jr|Sr|[A-Z])\.")
W = re.compile(r"[A-Za-z]+(?:['-][A-Za-z]+)*")
SUBORD = set("because although though while whereas since unless until if when whenever where after before that which who whom whose".split())
BE = set("was were is are be been being am".split())

def norm(t):
    return t.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')

def sentences(p):
    p = ABBR.sub(lambda m: m.group(0)[:-1], norm(p))
    return [s for s in re.split(r"(?<=[.!?])['\")]*\s+", p) if W.search(s)]

def metrics(text):
    paras = [p for p in text.split("\n") if p.strip() and not p.startswith("#")]
    sp = [sentences(p) for p in paras]
    sp = [s for s in sp if s]
    S = [s for q in sp for s in q]
    L = [len(W.findall(s)) for s in S]
    words = [w.lower() for s in S for w in W.findall(s)]
    n, N = len(words), len(S)
    k = lambda c: round(1000 * c / n, 2)
    c = Counter(words)
    first = [W.findall(s)[0].lower() for s in S]
    joined = norm("\n".join(paras))
    q = sorted(L)
    diffs = [abs(a - b) for a, b in zip(L, L[1:])] or [0]
    ly = [w for w in words if w.endswith("ly") and len(w) > 4 and w not in ("only", "billy", "family", "early", "reply", "ugly", "holy", "really")]
    return {
        "sent_mean": round(st.mean(L), 2), "sent_median": st.median(L),
        "sent_p10": q[N // 10], "sent_p90": q[9 * N // 10],
        "sent_pct_le5": round(100 * sum(x <= 5 for x in L) / N, 1),
        "sent_pct_ge25": round(100 * sum(x >= 25 for x in L) / N, 1),
        "sent_jump_mean": round(st.mean(diffs), 2),
        "para_sents_mean": round(st.mean(map(len, sp)), 2),
        "para_pct_one_sentence": round(100 * sum(len(s) == 1 for s in sp) / len(sp), 1),
        "para_last_sent_mean": round(st.mean(len(W.findall(s[-1])) for s in sp if len(s) > 2), 2) if any(len(s) > 2 for s in sp) else 0,
        "word_len_mean": round(st.mean(map(len, words)), 2),
        "pct_words_ge8_letters": round(100 * sum(len(w) >= 8 for w in words) / n, 1),
        "commas_per_1k": k(joined.count(",")), "semicolons_per_1k": k(joined.count(";")),
        "colons_per_1k": k(joined.count(":")), "exclaims_per_1k": k(joined.count("!")),
        "questions_per_1k": k(joined.count("?")),
        "and_per_1k": k(c["and"]), "but_per_1k": k(c["but"]), "so_per_1k": k(c["so"]),
        "be_verbs_per_1k": k(sum(c[w] for w in BE)), "had_per_1k": k(c["had"]),
        "subordinators_per_1k": k(sum(c[w] for w in SUBORD)),
        "ly_adverbs_per_1k": k(len(ly)), "said_per_1k": k(c["said"]),
        "pct_start_and_but_so": round(100 * sum(f in ("and", "but", "so") for f in first) / N, 1),
        "pct_start_pronoun": round(100 * sum(f in ("he", "she", "it", "they", "i", "we") for f in first) / N, 1),
        "pct_start_there": round(100 * sum(f == "there" for f in first) / N, 1),
    }

if __name__ == "__main__":
    m = metrics(open(sys.argv[1], encoding="utf-8").read())
    if len(sys.argv) < 3:
        print(json.dumps(m, indent=1))
    else:
        t = json.load(open(sys.argv[2]))
        print(f"{'metric':26}{'yours':>9}{'target':>9}")
        for key, v in m.items():
            off = abs(v - t[key]) > max(0.35 * abs(t[key]), 0.75)
            print(f"{key:26}{v:9}{t[key]:9}{'  <-- off' if off else ''}")
