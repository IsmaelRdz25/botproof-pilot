import csv,sys,re
from datetime import date,timedelta
cols="company_name,domain,country,industry,employee_range,fit_reason,why_now_signal,signal_date,source_url,source_quote,contact_route_url,fit_score".split(',')
rows=list(csv.DictReader(open(sys.argv[1],encoding='utf-8')))
assert rows and list(rows[0])==cols, 'columns mismatch'
seen=set(); cutoff=date.today()-timedelta(days=90)
for i,r in enumerate(rows,2):
 d=r['domain'].lower(); assert d not in seen, f'duplicate {i}'; seen.add(d)
 assert r['source_url'].startswith('http') and r['contact_route_url'].startswith('http'), f'url {i}'
 assert date.fromisoformat(r['signal_date'])>=cutoff, f'stale {i}'
 assert not re.search(r'[A-Za-z0-9._%+-]+@(gmail|yahoo|hotmail|outlook)\.',str(r)), f'personal email {i}'
print(f'OK {len(rows)} rows')
