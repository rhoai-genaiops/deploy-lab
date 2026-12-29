import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    it=topo_items(pg)
    for k,v in it.items(): print(k, int(v['x']),int(v['y']),int(v['w']),int(v['h']))
    pg.screenshot(path='/tmp/shots/sj/w-topo0.png'); b.close()
