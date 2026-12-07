import pandas as pd, numpy as np
D="<brain-root>/findings/market-regimes/tables/"
s=pd.read_csv(D+"by_regime.csv"); T=pd.read_parquet(D+"trades_labeled.parquet")
sized=set(T[T.f<1].strategy)
def fs(x,g):
    if g<=0 or np.isnan(x): return "gross ≤ 0"
    return f"{x:.0f}%" if x<1000 else ">10× gross"
out=[]
for rg in ["Rising","Sideways","Falling"]:
    x=s[s.regime==rg].sort_values(["trades"],ascending=False)
    x=pd.concat([x[x.trades>=30].sort_values("net_mean",ascending=False),x[x.trades<30].sort_values("net_mean",ascending=False)])
    out.append(f"\n### {rg} stretches — every strategy, best to worst after Kraken fees\n")
    out.append("| strategy | family | trades | before fees, avg/trade | after Kraken fees, avg/trade | at ~0.10% fee, avg/trade | win rate after fees | account total before → after fees | fees as share of gross profit | note |")
    out.append("|---|---|---:|---:|---:|---:|---:|---|---|---|")
    for _,r in x.iterrows():
        tot=f"{r.total_gross:+.1f}% → {r.total_net:+.1f}%" if r.strategy in sized else "n/a (unsized screen)"
        out.append(f"| {r.strategy} | {r.family} | {int(r.trades)} | {r.gross_mean:+.2f}% | {r.net_mean:+.2f}% | {r.bus_mean:+.2f}% | {r.win_rate:.0f}% | {tot} | {fs(r.fee_share,r.total_gross)} | {'too few to judge' if r.trades<30 else ''} |")
open(D+"regime_tables.md","w").write("\n".join(out)+"\n")
e=pd.read_csv(D+"by_era.csv"); e=e[e.trades>=30]
ERAS=["2017 bull","2018 bear","2019-20 chop","2020-21 bull","2022 bear","2023-24 recovery","2025-26"]
o=["| strategy | "+" | ".join(ERAS)+" |","|---|"+"---:|"*len(ERAS)]
for st,g in e.groupby("strategy"):
    g=g.set_index("era")
    o.append(f"| {st} | "+" | ".join(f"{g.gross_mean[k]:+.2f} / {g.net_mean[k]:+.2f}" if k in g.index else "—" for k in ERAS)+" |")
open(D+"era_table.md","w").write("\n".join(o)+"\n")
