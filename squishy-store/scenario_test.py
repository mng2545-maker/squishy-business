"""Scenario test: which selling model makes the most profit and sells the $28 batch fastest.
All demand numbers are GUESSES (ranges), not data. Unit costs are Michelle's real costs.
Assumed batch mix for $28: 120 mini mochis ($15.60) + 25 stress balls ($11.50) + 15 gift bags ($0.90).
Calendar: week 1 starts Nov 30; weeks 1-3 = pre-finals/finals rush; weeks 4-7 = winter break (no sales); week 8+ = spring term.
"""
import random, statistics as st, json
C={"m":0.13,"b":0.46,"g":0.06}; BATCH={"m":120,"b":25,"g":15}; SPENT=28.0
# products: price, units used (mochi, ball, bag)
P={"pack":(10,{"m":5,"b":2,"g":1}),"set":(5,{"m":3,"b":1,"g":1}),"mystery":(3,{"m":3,"b":0.25,"g":1}),
   "trio":(2.5,{"m":3,"b":0,"g":0}),"ball":(3,{"m":0,"b":1,"g":0}),"single":(1,{"m":1,"b":0,"g":0}),
   "org_m":(30,{"m":50,"b":0,"g":0}),"org_b":(30,{"m":0,"b":20,"g":0})}
def season(w):  # demand multiplier by week
    if w<=3: return 1.3 if w>=2 else 1.0
    if w<=7: return 0.0
    return 0.8
MODELS={
 "Pop-up table":       dict(mix={"trio":.45,"ball":.25,"set":.2,"single":.1},rate=(16,40),hrs_wk=6,hrs_sale=0,finals_boost=1.0),
 "Pre-order drops (squish set)": dict(mix={"set":1},rate=(5,15),hrs_wk=1.5,hrs_sale=.1,finals_boost=1.0),
 "Finals care packs only": dict(mix={"pack":1},rate=(6,18),hrs_wk=2,hrs_sale=.15,finals_only=True),
 "Mystery bags":       dict(mix={"mystery":1},rate=(5,15),hrs_wk=1,hrs_sale=.05),
 "Bulk orders for orgs": dict(org=True,p=(.15,.4),hrs_wk=3),
 "NEW: Finals Drop menu (pre-order: pack + set + mystery + trio)": dict(mix={"pack":.35,"set":.25,"mystery":.25,"trio":.15},rate=(10,25),hrs_wk=2,hrs_sale=.12),
 "NEW: Finals Drop menu + dorm delivery ($1 fee)": dict(mix={"pack":.35,"set":.25,"mystery":.25,"trio":.15},rate=(11.5,28.75),hrs_wk=2,hrs_sale=.37,fee=1),
 "NEW: Pop-up + pre-order sign-up sheet": dict(mix={"trio":.3,"ball":.15,"set":.3,"pack":.25},rate=(18,42),hrs_wk=6.5,hrs_sale=.05),
}
FALLBACK=["pack","set","mystery","trio","ball","single"]
def can(stock,u,buy_bags=True):
    return stock["m"]>=u["m"] and stock["b"]>=u["b"]-1e-9
def run(cfg,rng):
    stock=dict(BATCH); rev=0; extra=0; hrs=0; sold=0; sellout=None; balls_frac=0.0
    lam=rng.uniform(*cfg.get("rate",(0,0))); p=rng.uniform(*cfg.get("p",(0,0)))
    for w in range(1,13):
        s=season(w)
        if cfg.get("finals_only") and w>3: s=0.1*s
        if s==0: continue
        keys=["org_m","org_b"] if cfg.get("org") else list(cfg["mix"])
        if not any(can(stock,P[k][1] if k!="mystery" else {"m":3,"b":0}) for k in keys):
            break  # nothing left this model can sell; stop spending time
        hrs+=cfg["hrs_wk"]
        if cfg.get("org"):
            if rng.random()<p*s:
                k="org_m" if (stock["m"]>=50 and (stock["b"]<20 or rng.random()<.5)) else "org_b"
                pr,u=P[k]
                if can(stock,u): stock["m"]-=u["m"]; stock["b"]-=u["b"]; rev+=pr; sold+=1
        else:
            n=sum(1 for _ in range(200) if rng.random()<lam*s/200)  # ~Poisson
            for _ in range(n):
                r=rng.random(); acc=0; want=None
                for k,v in cfg["mix"].items():
                    acc+=v
                    if r<=acc: want=k; break
                want=want or list(cfg["mix"])[-1]
                choices=[want]+[f for f in FALLBACK if f!=want and f in cfg["mix"]]
                for k in choices:
                    pr,u=P[k]
                    if k=="mystery":
                        u=dict(u); u["b"]=1 if (stock["b"]>=1 and rng.random()<.25) else 0
                    if can(stock,u):
                        stock["m"]-=u["m"]; stock["b"]-=u["b"]
                        if stock["g"]>=u["g"]: stock["g"]-=u["g"]
                        else: extra+=C["g"]*u["g"]
                        rev+=pr+cfg.get("fee",0); sold+=1; hrs+=cfg["hrs_sale"]; break
        if sellout is None and not any(can(stock,P[k][1] if k!="mystery" else {"m":3,"b":0}) for k in keys): sellout=w
    left=stock["m"]*C["m"]+stock["b"]*C["b"]
    return dict(profit=rev-SPENT-extra,rev=rev,hrs=hrs,sellout=sellout,left=left,
                before_break=sellout is not None and sellout<=3)
out=[]
for name,cfg in MODELS.items():
    rng=random.Random(42); R=[run(cfg,rng) for _ in range(3000)]
    prof=[r["profit"] for r in R]; hrs=[r["hrs"] for r in R]
    so=[r["sellout"] or 13 for r in R]
    out.append(dict(model=name,median_profit=round(st.median(prof),2),p10_profit=round(sorted(prof)[300],2),
      p90_profit=round(sorted(prof)[2700],2),median_hours=round(st.median(hrs),1),
      profit_per_hour=round(st.median([r["profit"]/r["hrs"] for r in R if r["hrs"]>0]),2),
      pct_sold_out_before_break=round(100*sum(r["before_break"] for r in R)/len(R)),
      median_sellout_week=st.median(so),median_leftover_cost=round(st.median([r["left"] for r in R]),2)))
out.sort(key=lambda d:(-d["median_profit"]))
for d in out: print(json.dumps(d))
json.dump(out,open("/mnt/project-files/squishy-store/scenario_results.json","w"),indent=1)
