import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(2500); dismiss(pg)
    nav=pg.locator('nav'); nav.get_by_text('Gen AI studio',exact=True).click(); pg.wait_for_timeout(500)
    nav.get_by_text('Prompts',exact=True).click(); pg.wait_for_timeout(4000)
    main=pg.locator('main'); btn=main.get_by_role('button',name='Or create a prompt manually')
    boxes(pg,[nav.locator('button').filter(has_text='Gen AI studio').first, nav.get_by_role('link').filter(has_text='Prompts').first, main.get_by_role('button',name='user1-canopy').first, btn])
    shot(pg,'/tmp/shots/sj/ch2/prompt-registry.png')
    btn.click(); pg.wait_for_timeout(3000)
    pg.screenshot(path='/tmp/shots/sj/w-create.png')
    print([ (i.get_attribute('id'),i.get_attribute('placeholder'),i.get_attribute('aria-label')) for i in pg.locator('input, textarea').all()])
    print([x.inner_text()[:30] for x in pg.get_by_role('button').all() if x.inner_text().strip()][-6:])
    b.close()
