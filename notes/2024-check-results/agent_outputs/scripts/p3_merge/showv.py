import pandas as pd,sys
d=pd.read_csv(sys.argv[1],dtype=str).fillna('')
full=len(sys.argv)>2
for i,x in d.iterrows():
    if x.verdict=='CONFIRMED' and not full:
        print(f"v{i+1} [{x.source_agent}] {x.hit_ref[:140]} | CONF | corr={x.corrected_values[:300]} | notes={x.notes[:250]}")
    else:
        print(f"v{i+1} [{x.source_agent}] {x.hit_ref} | {x.verdict} | corr={x.corrected_values} | ev={x.evidence[:700]} | notes={x.notes[:600]}")
