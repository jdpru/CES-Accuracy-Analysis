import pandas as pd, sys
def load(path):
    d=pd.read_csv(path, keep_default_na=False, dtype=str)
    d['line']=d.index+2
    d=d[d.year=='2024'].copy()
    d['v']=pd.to_numeric(d.candidatevotes,errors='coerce')
    return d
