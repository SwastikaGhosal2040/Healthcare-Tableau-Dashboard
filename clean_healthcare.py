"""Clean the raw healthcare CSV. Usage: python clean_healthcare.py raw.csv cleaned.csv"""
import re, sys
import pandas as pd
raw = pd.read_csv(sys.argv[1]); d = raw.copy()
for c in d.select_dtypes(exclude='number'): d[c] = d[c].str.strip().str.replace(r'\s+', ' ', regex=True)

# 1. Names: jUmBLeD -> Proper Case (keep MD / PhD / II / III ...)
KEEP = {'md':'MD','dds':'DDS','phd':'PhD','dvm':'DVM','ii':'II','iii':'III','iv':'IV'}
d['Name'] = d['Name'].map(lambda s: ' '.join(KEEP.get(w.lower(), w.lower().title()) for w in s.split()))

# 2. The same admission entered twice (every field equal, only the age differs by 0-5 years)
key = [c for c in d.columns if c != 'Age']
d = d.drop_duplicates(key, keep='first')

# 3. Hospital names with scrambled word order
SUF = {'LLC','Ltd','Inc','PLC','Group'}
def hosp(h):
    w = [x for x in h.replace(',', ' ').split() if x != 'and']
    s = [x for x in w if x in SUF]; n = [x for x in w if x not in SUF and x != 'Sons']
    if 'Sons' in w: return ' '.join(n) + ' and Sons'
    if s: return ' '.join(n + s)
    if len(n) == 3: return f'{n[0]}, {n[1]} and {n[2]}'
    return ' '.join(n)
d['Hospital (Raw)'] = d['Hospital']; d['Hospital'] = d['Hospital'].map(hosp)

# 4. Types + helper columns (age bands are the ones used in class)
a, z = pd.to_datetime(d['Date of Admission']), pd.to_datetime(d['Discharge Date'])
d['Length of Stay'] = (z - a).dt.days
d['Admission Year'] = a.dt.year
d['Age Group'] = pd.cut(d['Age'], [-1, 17, 59, 200], labels=['Minor', 'Adult', 'Senior Citizen']).astype(str)
d['Billing Amount'] = d['Billing Amount'].round(2)
d['Billing Flag'] = (d['Billing Amount'] < 0).map({True: 'Negative - check', False: 'OK'})
d.insert(0, 'Admission ID', range(1, len(d) + 1))
d.to_csv(sys.argv[2], index=False, encoding='utf-8')

# ---- checks
assert d['Name'].nunique() == raw['Name'].str.lower().nunique()
assert (d['Length of Stay'] > 0).all() and not d.isna().any().any()
print('rows', len(raw), '->', len(d), '| patients', d['Name'].nunique(), '| hospitals', raw.Hospital.nunique(), '->', d.Hospital.nunique())
print('billing', raw['Billing Amount'].sum(), '->', d['Billing Amount'].sum(), '| negatives', (d['Billing Amount'] < 0).sum())
