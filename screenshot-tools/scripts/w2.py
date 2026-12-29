import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/models/catalog'); pg.wait_for_timeout(7000); dismiss(pg)
    x=pg.locator('main button[aria-label*="lose"]').first
    if x.count(): x.click(); pg.wait_for_timeout(800)
    om=pg.locator('main').get_by_text('Other Models',exact=True).first; om.click(); pg.wait_for_timeout(4000)
    card=pg.locator('main').get_by_text('TinyLlama-1.1B-Chat-v1.0',exact=True).first
    cardbox=card.locator('xpath=ancestor::*[contains(@class,"card")][1]')
    nav=pg.locator('nav').first
    pg.mouse.move(5,5); boxes(pg,[nav.get_by_role('link',name='Models').first, om, cardbox if cardbox.count() else card]); shot(pg,'ch9/model-catalog.png')
    card.click(); pg.wait_for_timeout(5000); pg.mouse.move(5,5)
    dep=pg.get_by_role('button',name='Deploy').first
    print([x.inner_text() for x in pg.locator('main').get_by_role('button').all()][:10])
    boxes(pg,[dep]); shot(pg,'ch9/model-catalog-2.png')
    dep.click(); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    print(pg.url); pg.screenshot(path='ch9/dbg-wiz1.png'); print(pg.locator('main, [role=dialog]').last.inner_text()[:1500])
    b.close()
