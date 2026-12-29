import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
exec(open('k6.py').read().split('with sync_playwright')[0].split('from lib import *')[1])
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    n=nodes(pg); a=n['w:ds-pipeline-dspa']; m=n['w:mariadb-dspa']; S=m['x']-a['x']
    for k in ['w:ds-pipeline-dspa','w:mariadb-dspa']:
        v=nodes(pg)[k]; drag(pg,k,v['x']+v['w']/2-S,v['y']+v['h']*0.35)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1200)
    pg.get_by_role('button',name='Zoom Out').click(); pg.wait_for_timeout(1000)
    sx,sy=1450,600; pg.mouse.move(sx,sy); pg.mouse.down(); pg.mouse.move(sx+30,sy-35,steps=10); pg.mouse.up(); pg.wait_for_timeout(800)
    pg.mouse.move(5,5); pg.wait_for_timeout(500)
    shot(pg,'/tmp/shots/sj/ch4/dspa-s4.png'); b.close()
