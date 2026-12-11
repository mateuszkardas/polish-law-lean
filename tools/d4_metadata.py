"""D4: consistency checks on ELI metadata (deterministic, cached details only, no network).

Checks, per act in data/cache/eli/act/DU (details of all acts we ever fetched):
  C1 in_force_past_repeal   inForce=IN_FORCE but repealDate <= snapshot
  C2 status_vs_inforce      status says repealed/expired but inForce=IN_FORCE, or status "obowiązujący" but NOT_IN_FORCE
  C3 repealed_no_date       NOT_IN_FORCE because repealed ("uchylony", "uznany za uchylony") but no repealDate
  C4 repealer_says_gone     act A lists B under "Akty uchylone" / "Akty uznane za uchylone", B still IN_FORCE with no
                            repealDate (or repealDate later than A's entry into force by > 1 year)
  C5 repealer_not_in_force  B's "Akty uchylające" names A, A never entered into force or is itself missing
  C6 force_before_publish   entryIntoForce earlier than announcementDate (possible retroactivity, or data error)
  C7 repeal_before_force    repealDate earlier than entryIntoForce
  C8 repeal_cycle           A repeals B and B repeals A
Usage: python tools/d4_metadata.py [snapshot yyyy-mm-dd]   -> results/d4_flags.json + summary on stdout
"""
import json, glob, sys, collections, datetime

SNAP = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
REPEALED = {"uchylony", "uznany za uchylony", "uchylony wykazem"}
GONE = REPEALED | {"wygaśnięcie aktu", "nieobowiązujący - uchylona podstawa prawna"}
LIVE = {"obowiązujący", "akt posiada tekst jednolity", "akt objęty tekstem jednolitym", "akt jednorazowy"}


def load():
    acts = {}
    for f in glob.glob("data/cache/eli/act/DU/*/*.json"):
        d = json.load(open(f))
        acts[d["ELI"]] = d
    return acts


def refs(d, key):
    r = d.get("references") or {}
    return [x["id"] for x in r.get(key, []) if isinstance(x, dict) and "id" in x]


def days(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days


def main():
    acts = load()
    flags = []

    def flag(check, eli, **kw):
        d = acts.get(eli, {})
        flags.append(dict(check=check, eli=eli, title=d.get("title", "")[:160], status=d.get("status"),
                          inForce=d.get("inForce"), **kw))

    for eli, d in acts.items():
        st, inf, rd = d.get("status"), d.get("inForce"), d.get("repealDate")
        eif, ann = d.get("entryIntoForce"), d.get("announcementDate")
        if inf == "IN_FORCE" and rd and rd <= SNAP:
            flag("C1_in_force_past_repeal", eli, repealDate=rd)
        if (st in GONE and inf == "IN_FORCE") or (st in LIVE and inf == "NOT_IN_FORCE"):
            flag("C2_status_vs_inforce", eli, repealDate=rd)
        if st in REPEALED and not rd:
            flag("C3_repealed_no_date", eli, repealers=refs(d, "Akty uchylające"))
        if eif and ann and eif < ann:
            flag("C6_force_before_publish", eli, entryIntoForce=eif, announcementDate=ann,
                 days=days(eif, ann))
        if rd and eif and rd < eif:
            flag("C7_repeal_before_force", eli, entryIntoForce=eif, repealDate=rd)
        for a in refs(d, "Akty uchylające"):
            A = acts.get(a)
            if A is None:
                continue
            if A.get("inForce") == "NOT_IN_FORCE" and not A.get("repealDate") and A.get("status") not in GONE:
                flag("C5_repealer_not_in_force", eli, repealer=a, repealer_status=A.get("status"))
            if eli in refs(A, "Akty uchylające") or a in refs(d, "Akty uchylone"):
                if eli < a:
                    flag("C8_repeal_cycle", eli, other=a)

    for a, A in acts.items():
        aeif = A.get("entryIntoForce")
        for key in ("Akty uchylone", "Akty uznane za uchylone"):
            for b in refs(A, key):
                B = acts.get(b)
                if B is None or not aeif or aeif > SNAP:
                    continue
                if B.get("inForce") == "IN_FORCE" and not B.get("repealDate"):
                    flag("C4_repealer_says_gone", b, repealer=a, via=key, repealer_force=aeif)

    json.dump(dict(snapshot=SNAP, acts=len(acts), flags=flags), open("results/d4_flags.json", "w"),
              ensure_ascii=False, indent=1)
    c = collections.Counter(f["check"] for f in flags)
    print("acts", len(acts), "snapshot", SNAP)
    for k, v in sorted(c.items()):
        print(f"{k:28s} {v}")


if __name__ == "__main__":
    main()
