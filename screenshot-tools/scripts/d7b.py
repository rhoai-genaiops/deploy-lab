import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-canopy?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500)
    it=topo_items(pg); ui=it['helm-release:canopy-ui']; be=it['helm-release:canopy-backend']
    cx_ui=ui['x']+ui['w']/2; cx_be=be['x']+be['w']/2; bottom=max(ui['y']+ui['h'],be['y']+be['h'])
    step=cx_be-cx_ui; row2=bottom+ (ui['h']*0.95)
    topo_arrange(pg,[('group:ogx',(cx_ui,row2)),('workload:user1-canopy',(cx_be,row2)),('workload:genai-pgvector',(cx_be+step,row2))])
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500); pg.mouse.move(5,5); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/shots/sj/w-arranged.png'); b.close()
