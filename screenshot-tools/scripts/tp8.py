import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k6.py').read().split('with sync_playwright')[0])
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500)
    drag(pg,'part-of:group:trustyai',1370,300)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500); pg.mouse.move(5,5); pg.wait_for_timeout(500)
    n=nodes(pg); g=n['part-of:group:trustyai']; be=n['helm-release:canopy-backend']
    class B:
        def __init__(s,r): s.r=r
        def bounding_box(s): return s.r
    nav=pg.locator('nav').first
    boxes(pg,[B({'x':g['x'],'y':g['y'],'width':g['w'],'height':g['h']+30})]); shot(pg,'ch7/canopy-topology.png')
    b.close()
