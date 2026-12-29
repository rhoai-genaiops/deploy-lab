import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy')
    link=pg.locator('a[href*="canopy-ui-user1-canopy"]').first
    boxes(pg,[link],pad=4); shot(pg,'/tmp/shots/sj/ch3/update-canopy-ui-4.png')
    # Prompts in user1-toolings
    pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(3000); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Gen AI studio',exact=True).click(); pg.wait_for_timeout(500)
    nav.get_by_text('Prompts',exact=True).click(); pg.wait_for_timeout(4000)
    pg.locator('main').get_by_role('button',name='user1-canopy').first.click(); pg.wait_for_timeout(800)
    pg.get_by_role('menuitem',name='user1-toolings').first.click(); pg.wait_for_timeout(4000)
    main=pg.locator('main'); btn=main.get_by_role('button',name='Or create a prompt manually')
    print('btn', btn.count(), [x.inner_text()[:30] for x in main.get_by_role('button').all() if x.inner_text().strip()][:6])
    boxes(pg,[nav.locator('button').filter(has_text='Gen AI studio').first, nav.get_by_role('link').filter(has_text='Prompts').first, main.get_by_role('button',name='user1-toolings').first]+([btn] if btn.count() else []))
    shot(pg,'/tmp/shots/sj/ch3/prompt-toolings.png')
    b.close()
