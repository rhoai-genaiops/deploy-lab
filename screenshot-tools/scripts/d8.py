import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy')
    boxes(pg,[topo_box(topo_items(pg)['helm-release:canopy-backend'])],pad=6)
    shot(pg,'/tmp/shots/sj/ch3/canopy-be-ocp.png'); b.close()
