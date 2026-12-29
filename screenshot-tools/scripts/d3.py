import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p,1500,1100); pg.goto(RHOAI+'projects/user1-canopy/spawner'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000); dismiss(pg)
    pg.locator('#workbench-name').fill('user1-canopy')
    pg.get_by_placeholder('Select one').click(); pg.wait_for_timeout(1200)
    opts=[o.inner_text().split('\n')[0] for o in pg.get_by_role('option').all()]; print(opts)
    pg.get_by_role('option').filter(has_text='AI501 - Custom Code Server').first.click(); pg.wait_for_timeout(1000)
    pg.get_by_role('button',name='Create workbench').click(); pg.wait_for_timeout(6000); print(pg.url)
    b.close()
