import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k6.py').read().split('with sync_playwright')[0].split('from lib import *')[1])
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    for k,v in nodes(pg).items(): print(k, [int(v[a]) for a in 'xywh'])
    print('--- drag s4 job to 700,500')
    drag(pg,'w:s4-cre…uckets',700,500)
    v=nodes(pg)['w:s4-cre…uckets']; print([int(v[a]) for a in 'xywh'])
    b.close()
