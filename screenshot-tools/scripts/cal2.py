import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k6.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500)
    n=nodes(pg)
    for k,v in n.items():
        if 'calendar' in k or 'canopy-mcp' in k or 'mcp' in k: print(k,{a:int(v[a]) for a in 'xywh'})
    pg.mouse.move(5,5); pg.screenshot(path='ch8/dbg-topo.png'); b.close()
