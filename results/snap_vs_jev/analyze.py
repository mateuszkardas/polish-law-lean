import json, random, statistics as st, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
ROOT = Path(__file__).resolve().parents[2]


def auc(pos, neg):
    if not pos or not neg:
        return float("nan")
    return sum((a > b) + 0.5 * (a == b) for a in pos for b in neg) / len(pos) / len(neg)


def boot_auc(lab, p, n=1000, seed=1):
    rng = random.Random(seed)
    idx = list(range(len(lab)))
    vals = []
    for _ in range(n):
        s = [rng.choice(idx) for _ in idx]
        pos = [p[i] for i in s if lab[i] == 1]
        neg = [p[i] for i in s if lab[i] == 0]
        if pos and neg:
            vals.append(auc(pos, neg))
    vals.sort()
    return vals[int(0.025 * len(vals))], vals[int(0.975 * len(vals))]


def lat(rows):
    L = sorted(r["latency"] for r in rows if r.get("latency") is not None)
    if not L:
        return "-"
    return f"{st.median(L):.2f} / {L[int(0.9 * (len(L) - 1))]:.2f}"


def d1(name):
    print(f"\n## D1 {name}")
    print("| model | n (pos/neg) | AUC [95% CI] | mean P pos | mean P neg | t=0.5: flag-prec / flag-recall | t=0.3: flag-prec / flag-recall | errors | lat med/p90 s | tok/item |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for m in ["jev", "snap", "snapbatch"]:
        f = RAW / f"d1_{name}_{m}.json"
        if not f.exists():
            continue
        d = json.load(open(f))
        rows = d["rows"]
        ok = [r for r in rows if r["p"] is not None]
        lab, p = [r["label"] for r in ok], [r["p"] for r in ok]
        pos = [x for x, l in zip(p, lab) if l == 1]
        neg = [x for x, l in zip(p, lab) if l == 0]
        lo, hi = boot_auc(lab, p)
        cells = []
        for t in (0.5, 0.3):
            fl = [l for x, l in zip(p, lab) if x < t]
            prec = sum(1 for l in fl if l == 0) / len(fl) if fl else float("nan")
            rec = sum(1 for l in fl if l == 0) / len(neg)
            cells.append(f"{prec:.2f} / {rec:.2f} ({len(fl)} fl.)")
        reqs = d.get("requests", rows)
        errs = sum(1 for r in reqs if r.get("error")) + (len(rows) - len(ok) if "requests" in d else 0)
        tok = sum(r.get("in_tok", 0) for r in reqs) / len(rows)
        lt = lat(reqs)
        print(f"| {m} | {len(ok)} ({len(pos)}/{len(neg)}) | {auc(pos, neg):.3f} [{lo:.3f}–{hi:.3f}] | {st.mean(pos):.2f} | "
              f"{st.mean(neg):.2f} | {cells[0]} | {cells[1]} | {errs} | {lt} | {tok:.0f} |")


# ---------------- D5 labels (only from results/d5_findings.md / .json; see report)
CONFIRMED = [3, 4, 5, 6, 7, 20, 21, 22, 23, 24, 36, 37, 41, 42, 46, 47, 60, 73, 77, 78, 79, 80, 90]
CONDITIONAL = [16, 17, 31, 44, 53, 55, 62, 65, 70, 88, 91]
EXHAUSTED = [0, 1, 2, 8, 10, 12, 18, 19, 61, 82, 84, 87]
OTHER_REJ = [9, 14, 15, 26, 28, 29, 30, 32, 33, 34, 35, 38, 40, 43, 45, 48, 49, 50, 51, 52, 54, 56, 57, 58, 63, 68,
             71, 72, 76, 83, 85, 86, 92, 94]


def gold(i):
    return ("standing" if i in CONFIRMED else "conditional" if i in CONDITIONAL else "exhausted" if i in EXHAUSTED
            else "other_rej" if i in OTHER_REJ else None)


def exp_hits_topk(scores, pos, k):
    """expected #pos in top-k with random tie-breaking"""
    order = sorted(set(scores.values()), reverse=True)
    hits, taken = 0.0, 0
    for v in order:
        grp = [i for i, s in scores.items() if s == v]
        g_pos = sum(1 for i in grp if i in pos)
        if taken + len(grp) <= k:
            hits += g_pos
            taken += len(grp)
        else:
            hits += g_pos * (k - taken) / len(grp)
            break
    return hits


def d5():
    print("\n## D5")
    allrows = [json.loads(l) for l in open(ROOT / "data/flags/d5_triage.jsonl")]
    labelled = CONFIRMED + CONDITIONAL + EXHAUSTED
    print(f"labelled kind set: {len(CONFIRMED)} standing(confirmed) / {len(CONDITIONAL)} conditional / {len(EXHAUSTED)} exhausted; other rejected {len(OTHER_REJ)}; unlabelled {95 - len(labelled) - len(OTHER_REJ)}")
    res = {}
    for m in ["jev_orig", "jev", "snap", "snapfull"]:
        if m == "jev_orig":
            rows = [{"i": i, "kind": r["kind"], "probs": {"standing": r["p_standing"]}} for i, r in enumerate(allrows)]
            reqs = []
        else:
            f = RAW / f"d5_{m}.json"
            if not f.exists():
                continue
            d = json.load(open(f))
            rows = d["rows"]
            reqs = d.get("requests", rows)
        res[m] = rows
        K = {r["i"]: r["kind"] for r in rows}
        P = {r["i"]: (r["probs"] or {}).get("standing", 0.0) if r["kind"] else None for r in rows}
        okk = lambda i: (K[i] == "standing") if gold(i) == "standing" else (K[i] == "conditional") if gold(i) == "conditional" else (K[i] in ("one_off", "none"))
        acc = {g: sum(okk(i) for i in L) for g, L in [("standing", CONFIRMED), ("conditional", CONDITIONAL), ("exhausted", EXHAUSTED)]}
        pos = [P[i] for i in CONFIRMED if P[i] is not None]
        neg = [P[i] for i in CONDITIONAL + EXHAUSTED if P[i] is not None]
        negall = [P[i] for i in CONDITIONAL + EXHAUSTED + OTHER_REJ if P[i] is not None]
        lab = [1] * len(pos) + [0] * len(neg)
        lo, hi = boot_auc(lab, pos + neg)
        kept = lambda i: K[i] in ("standing", "periodic", "conditional")
        proj_rec = sum(kept(i) for i in CONFIRMED)
        proj_drop_exh = sum(not kept(i) for i in EXHAUSTED)
        st_rec = sum(K[i] == "standing" for i in CONFIRMED)
        st_fp = sum(K[i] == "standing" for i in CONDITIONAL + EXHAUSTED)
        sc = {i: P[i] for i in range(95) if P[i] is not None}
        tk = {k: exp_hits_topk(sc, set(CONFIRMED), k) for k in (10, 23, 40)}
        dist = {}
        for r in rows:
            dist[r["kind"]] = dist.get(r["kind"], 0) + 1
        errs = sum(1 for r in reqs if r.get("error"))
        tok = sum(r.get("in_tok", 0) for r in reqs)
        print(f"\n### {m}: dist {dist}; errors {errs}; tokens {tok}; lat {lat(reqs) if reqs else '-'}")
        print(f"kind acc: standing {acc['standing']}/{len(CONFIRMED)}, conditional {acc['conditional']}/{len(CONDITIONAL)}, exhausted->one_off/none {acc['exhausted']}/{len(EXHAUSTED)}; total {sum(acc.values())}/{len(labelled)}")
        print(f"AUC P(standing) confirmed vs cond+exh: {auc(pos, neg):.3f} [{lo:.3f}-{hi:.3f}]; vs all rejected: {auc(pos, negall):.3f}")
        print(f"project filter (kind in standing/periodic/conditional): confirmed kept {proj_rec}/{len(CONFIRMED)}, exhausted dropped {proj_drop_exh}/{len(EXHAUSTED)}")
        print(f"kind==standing: confirmed {st_rec}/{len(CONFIRMED)}, false standing among cond+exh {st_fp}/{len(CONDITIONAL + EXHAUSTED)}")
        print(f"expected confirmed in top-k by P(standing) over all 95: {', '.join(f'top{k}={v:.1f}' for k, v in tk.items())}")
    # disagreements
    if "jev" in res and "snap" in res:
        print("\n### disagreements on labelled (jev vs snap vs snapfull)")
        for i in labelled:
            ks = [res[m][i]["kind"] for m in ("jev", "snap", "snapfull") if m in res]
            if len(set(ks)) > 1:
                print(i, gold(i), ks, allrows[i]["act_title"][:60], allrows[i]["unit"])
        same = sum(res["jev"][i]["kind"] == res["snap"][i]["kind"] for i in range(95))
        print("jev==snap kind on all 95:", same)
        same = sum(res["jev"][i]["kind"] == res["jev_orig"][i]["kind"] for i in range(95))
        print("jev(now)==jev(orig, 10.12) kind on all 95:", same)


if __name__ == "__main__":
    for n in ["d1_calib", "d1_big", "d1_hard", "d1_m1silver"]:
        d1(n)
    d5()
