import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-canopy?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    pg.get_by_role('button',name='Zoom Out').click(); pg.wait_for_timeout(800)
    order=[('workload:genai-pgvector',(1250,650)),('workload:user1-canopy',(950,650)),('group:ogx',(650,640)),
           ('helm-release:canopy-backend',(950,330)),('helm-release:canopy-ui',(650,330))]
    topo_arrange(pg,order)
    print({k:(round(v['x']),round(v['y'])) for k,v in topo_items(pg).items()})
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(2000)
    pg.screenshot(path='/tmp/shots/sj/w-arranged.png')
    c.storage_state(path=STATE); b.close()
