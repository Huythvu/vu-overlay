import json,re,urllib.request
from pathlib import Path
base=Path(__file__).parent
catalog=json.loads((base/'catalog.json').read_text())
blocked=set(json.loads((base/'blocked.json').read_text()))
with urllib.request.urlopen('https://vu-ritual-library.glovedjive16.chatgpt.site/v1',timeout=25) as r:
    data=json.loads(r.read(1000000))
assert data['version']==1 and len(data['items'])<=6000
items=[]
for row in data['items']:
    assert set(row)=={'id','fp'} and row['id'] in catalog and re.fullmatch('[a-f0-9]{64}',row['fp'])
    if row['fp'] not in blocked and row['id']+':'+row['fp'] not in blocked: items.append(row)
(base/'items.json').write_text(json.dumps(dict(version=1,items=items),separators=(',',':'))+'\n')
