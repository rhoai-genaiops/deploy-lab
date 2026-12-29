import sys,re; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,950)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.get_by_role('button',name='Create API key').click(); pg.wait_for_timeout(2500)
    dlg=pg.locator('[role=dialog]').last
    dlg.locator('#api-key-name').fill('canopy-experiments')
    dlg.get_by_role('button',name='Typeahead menu toggle').click(); pg.wait_for_timeout(1000)
    pg.get_by_role('option').filter(has_text='Canopy').first.click(); pg.wait_for_timeout(800)
    dlg.get_by_role('button',name='On date').click(); pg.wait_for_timeout(800)
    pg.locator('.pf-v6-c-menu__item',has_text='Use max value of 90 days').first.click(); pg.wait_for_timeout(800)
    print(dlg.inner_text()[:600])
    pg.mouse.move(5,5)
    exp=dlg.locator('button',has_text='90 days').first
    boxes(pg,[dlg.locator('#api-key-name'), dlg.get_by_label('Type to filter'), exp if exp.count() else dlg, dlg.get_by_role('button',name='Create API key')])
    shot(pg,O+'maas-create-key.png')
    dlg.get_by_role('button',name='Cancel').click(); pg.wait_for_timeout(2000)
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('main table').first])
    shot(pg,O+'maas-keys-list.png')
    b.close()
