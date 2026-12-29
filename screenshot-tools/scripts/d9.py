import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy')
    g=topo_items(pg)['helm-release:canopy-ui']
    ks=[k for k in pg.locator('[data-type="helm-release"] .pf-topology__node__action-icon').all()]
    k=None
    for kk in ks:
        bb=kk.bounding_box()
        if bb and bb['width']>10 and bb['y']>g['y']+g['h'] and g['x']<bb['x']<g['x']+g['w']+40: k=kk
    print('kebab', k.bounding_box() if k else None)
    k.click(); pg.wait_for_timeout(1200)
    items=[x.inner_text() for x in pg.get_by_role('menuitem').all()]; print(items)
    up=pg.get_by_role('menuitem',name='Upgrade')
    boxes(pg,[k,up],pad=4)
    shot(pg,'/tmp/shots/sj/ch3/update-canopy-ui.png')
    up.click(); pg.wait_for_timeout(7000); print(pg.url)
    print([ (i.get_attribute('id') or '')[:40] for i in pg.locator('main input').all()][:20])
    b.close()
