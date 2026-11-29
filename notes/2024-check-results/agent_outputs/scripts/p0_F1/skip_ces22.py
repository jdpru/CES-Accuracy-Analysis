import sys, pandas as pd, json
R, OUT, PQ = sys.argv[1], sys.argv[2], sys.argv[3]
cb = pd.read_excel(R+'/code/CODEBOOK.xlsm', sheet_name='22', header=1).iloc[:,6:12]
cb.columns = ['mother','var','label','codes','exist','new']
cb = cb[cb['var'].astype(str).str.contains('_PARTY_rc|_CANDIDATE_rc')]
need = set(cb.mother) | {'inputstate_post'}
import pyarrow.parquet as pq
cols = pq.read_schema(PQ).names
# referenced slot columns
refs = set()
for n in cb.new: refs |= {x for x in str(n).split(',') if x not in ('Other','NA','Democrat','Republican')}
df = pd.read_parquet(PQ, columns=[c for c in need|refs if c in cols])
fips = {1:'ALABAMA',2:'ALASKA',4:'ARIZONA',5:'ARKANSAS',6:'CALIFORNIA',8:'COLORADO',9:'CONNECTICUT',10:'DELAWARE',11:'DISTRICT OF COLUMBIA',12:'FLORIDA',13:'GEORGIA',15:'HAWAII',16:'IDAHO',17:'ILLINOIS',18:'INDIANA',19:'IOWA',20:'KANSAS',21:'KENTUCKY',22:'LOUISIANA',23:'MAINE',24:'MARYLAND',25:'MASSACHUSETTS',26:'MICHIGAN',27:'MINNESOTA',28:'MISSISSIPPI',29:'MISSOURI',30:'MONTANA',31:'NEBRASKA',32:'NEVADA',33:'NEW HAMPSHIRE',34:'NEW JERSEY',35:'NEW MEXICO',36:'NEW YORK',37:'NORTH CAROLINA',38:'NORTH DAKOTA',39:'OHIO',40:'OKLAHOMA',41:'OREGON',42:'PENNSYLVANIA',44:'RHODE ISLAND',45:'SOUTH CAROLINA',46:'SOUTH DAKOTA',47:'TENNESSEE',48:'TEXAS',49:'UTAH',50:'VERMONT',51:'VIRGINIA',53:'WASHINGTON',54:'WEST VIRGINIA',55:'WISCONSIN',56:'WYOMING'}
df['STATE'] = pd.to_numeric(df.inputstate_post, errors='coerce').map(fips)
rows = []
for _, r in cb.iterrows():
    codes = [int(float(x)) for x in str(r.codes).split(',')]
    new = str(r.new).split(',')
    v = pd.to_numeric(df[r.mother], errors='coerce')
    valid = pd.Series(False, index=df.index)
    for c, n in zip(codes, new):
        if n == 'NA': continue
        hit = v == c
        if n in df.columns:
            s = df[n].astype(str).str.strip()
            hit &= df[n].notna() & (s != '') & (s != '__NA__')
        valid |= hit
    cnt = df[valid].groupby('STATE').size()
    for st, n in cnt.items(): rows.append((r['var'], st, int(n)))
resp = pd.DataFrame(rows, columns=['Race','State','n_resp'])
resp.to_csv(OUT+'/ces22_responses_by_state_race.csv', index=False)
sk = pd.read_csv(OUT+'/skip_conditions_checked.csv')
s22 = sk[sk.Year==2022].merge(resp, on=['State','Race'], how='left')
s22['n_resp'] = s22.n_resp.fillna(0).astype(int)
print(s22[['xlsx_row','State','Race','Reason','n_resp','returns_exist']].to_string())
# would-be LOUD failures: party race, responses>0, no returns, no skip
sl = pd.read_csv(OUT+'/sl_office_state_year.csv')
