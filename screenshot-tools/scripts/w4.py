import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from w3 import open_wiz, dump
with sync_playwright() as p:
    b,c,pg=start(p,h=1100); open_wiz(pg)
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(3000)
    nm=pg.locator('#model-deployment-name'); nm.fill('tinyllama'); pg.wait_for_timeout(800)
    print('res:', pg.locator('main').get_by_text('The resource name will be').first.inner_text())
    pg.get_by_text('Customize resource requests and limits').click(); pg.wait_for_timeout(1000)
    nums=pg.locator('main input[type=number]'); print('nums', nums.count(), [n.input_value() for n in nums.all()])
    print(pg.locator('main').inner_text()[pg.locator('main').inner_text().find('Customize'):][:600])
    pg.get_by_test_id('serving-runtime-template-selection-toggle').click(); pg.wait_for_timeout(1200)
    print('opts',[o.inner_text()[:80] for o in pg.locator('[role=menuitem], [role=option], .pf-v6-c-menu__item').all()][:20])
    pg.keyboard.press('Escape')
    pg.screenshot(path='ch9/dbg-s3b.png'); b.close()
