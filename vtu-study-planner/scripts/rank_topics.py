#!/usr/bin/env python3
"""Rank VTU topics from tagged past-paper questions.

Input JSON: list of {"year": "2024-Jun", "module": 1, "question": "Q1a",
                     "topic": "Process scheduling", "marks": 8}
Score (0-100) = 45% coverage (share of sessions the topic appeared in)
              + 30% marks weight (share of module marks it carried, scaled)
              + 25% recency (more weight on recent sessions).
Tiers: A >= 60, B >= 35, else C.
"""
import argparse, json, re
from collections import defaultdict

def sess_key(s):
    m = re.match(r"(\d{4})[-_ ]?(\w*)", str(s))
    if not m:
        return (0, 0)
    month = m.group(2).lower()[:3]
    order = {"jan": 1, "feb": 1, "jun": 2, "jul": 2, "dec": 0}.get(month, 1)
    return (int(m.group(1)), order)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--out", default="ranking.md")
    ap.add_argument("--json", default="ranking.json")
    a = ap.parse_args()
    data = json.load(open(a.input))
    sessions = sorted({d["year"] for d in data}, key=sess_key)
    n = len(sessions)
    rank_of = {s: i + 1 for i, s in enumerate(sessions)}
    mod_total = defaultdict(float)
    for d in data:
        mod_total[d["module"]] += float(d.get("marks", 0))
    agg = defaultdict(lambda: {"sessions": set(), "marks": 0.0, "count": 0, "qs": []})
    for d in data:
        k = (d["module"], d["topic"].strip().lower())
        e = agg[k]
        e["name"] = d["topic"].strip()
        e["sessions"].add(d["year"])
        e["marks"] += float(d.get("marks", 0))
        e["count"] += 1
        e["qs"].append(f'{d["year"]} {d.get("question","")}')
    rows = defaultdict(list)
    for (mod, _), e in agg.items():
        cov = len(e["sessions"]) / n
        mw = min(1.0, (e["marks"] / mod_total[mod]) * 5) if mod_total[mod] else 0
        rec = sum(rank_of[s] for s in e["sessions"]) / sum(range(1, n + 1))
        rec = min(1.0, rec * 2.0)
        score = round(100 * (0.45 * cov + 0.30 * mw + 0.25 * rec), 1)
        tier = "A" if score >= 60 else "B" if score >= 35 else "C"
        last = max(e["sessions"], key=sess_key)
        rows[mod].append({
            "topic": e["name"], "years_seen": len(e["sessions"]), "of": n,
            "avg_marks": round(e["marks"] / e["count"], 1), "total_marks": e["marks"],
            "last_seen": last, "score": score, "tier": tier, "where": e["qs"]})
    out = [f"# VTU topic priority\n\nSessions analysed ({n}): {', '.join(sessions)}\n"]
    for mod in sorted(rows):
        rs = sorted(rows[mod], key=lambda r: -r["score"])
        out.append(f"\n## Module {mod}\n\n| Rank | Topic | Seen | Avg marks | Last seen | Score | Tier |\n|---|---|---|---|---|---|---|")
        for i, r in enumerate(rs, 1):
            out.append(f"| {i} | {r['topic']} | {r['years_seen']}/{r['of']} | {r['avg_marks']} | {r['last_seen']} | {r['score']} | {r['tier']} |")
        rows[mod] = rs
    open(a.out, "w").write("\n".join(out) + "\n")
    json.dump({str(k): v for k, v in rows.items()}, open(a.json, "w"), indent=2)
    print("\n".join(out))

if __name__ == "__main__":
    main()
