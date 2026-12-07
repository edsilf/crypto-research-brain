#!/usr/bin/env python3
"""SEC EDGAR: Strategy Inc (CIK 0001050446) 8-K list + primary documents (since 2020-08-01). <= 4 req/s."""
import json, os, time, requests
UA = {"User-Agent": "the Owner Research [email redacted]", "Accept-Encoding": "gzip, deflate"}
S = requests.Session(); S.headers.update(UA)
def g(url):
    for a in range(6):
        r = S.get(url, timeout=60)
        if r.status_code == 200: return r
        time.sleep(2 + 2 * a)
    raise RuntimeError(url + " " + str(r.status_code))
sub = g("https://data.sec.gov/submissions/CIK0001050446.json").json(); json.dump(sub, open("data/edgar_mstr.json", "w"))
tabs = [sub["filings"]["recent"]] + [g("https://data.sec.gov/submissions/" + f["name"]).json() for f in sub["filings"].get("files", [])]
rows = []
for t in tabs:
    for i, form in enumerate(t["form"]):
        if form == "8-K" and t["filingDate"][i] >= "2020-08-01":
            rows.append(dict(acc=t["accessionNumber"][i], filingDate=t["filingDate"][i], accepted=t["acceptanceDateTime"][i], doc=t["primaryDocument"][i], items=t.get("items", [""] * len(t["form"]))[i]))
os.makedirs("data/edgar_8k", exist_ok=True)
for x in rows:
    fn = f"data/edgar_8k/{x['acc']}.htm"
    if not os.path.exists(fn):
        url = f"https://www.sec.gov/Archives/edgar/data/1050446/{x['acc'].replace('-', '')}/{x['doc']}"
        open(fn, "w").write(g(url).text); time.sleep(0.3)
json.dump(rows, open("data/edgar_8k_index.json", "w"), indent=0); print("8-Ks", len(rows))
