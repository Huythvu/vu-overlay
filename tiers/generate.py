"""Generate English tier records from a pinned PoB2 Data directory and PoENavi v5.6.0 stat index."""
from pathlib import Path
import sys,json
import generator as g
root=Path(sys.argv[1]).resolve()
rev=sys.argv[2]
g.ROOT=root
data=g.build(root,root/'stats.json',root/'derived.json',rev)
out=dict(schema=1,game=sys.argv[5],revision=int(sys.argv[3]),source=data['source'],profiles={p['id']:p['category'] for p in data['profiles']},mods=[])
for e in data['entries']:
    if not e['parts'] or any(p['ranges'] is None or 'range_override_evidence' in p or p['text']['en'].count('#')!=len(p['ranges']) for p in e['parts']): continue
    parts=[[p['text']['en'],p['ranges']] for p in e['parts']]
    out['mods'].append([e['mod_id'],e['type'],e['profile_tiers'],parts])
print(len(data['entries']),len(out['mods']),len(out['profiles']))
Path(sys.argv[4]).write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf8')
if len(sys.argv)>6:
    prior=json.loads(Path(sys.argv[6]).read_bytes())
    old,new=[{r[0]:r[1:] for r in db['mods']} for db in (prior,out)]
    for key in sorted(old.keys()|new.keys()):
        if key not in old: print('Added',key)
        elif key not in new: print('Removed',key)
        elif old[key]!=new[key]:
            print('Changed',key,*(name for name,x,y in zip(('side','tiers','text/ranges'),old[key],new[key]) if x!=y))
    if prior['profiles']!=out['profiles']: print('Base profiles changed')
