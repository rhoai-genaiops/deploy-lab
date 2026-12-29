import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from fb3 import open_list
with sync_playwright() as p:
    b,c,pg=start(p); open_list(pg)
    pg.locator('main [role=row]').nth(1).get_by_text('Collecting constant',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    pg.get_by_role('button',name='Assess').first.click(); pg.wait_for_timeout(2500)
    for i in range(3):
        cards=pg.get_by_text('expected_result',exact=True)
        if not cards.count(): break
        card=cards.first.locator('xpath=ancestor::*[.//button][1]')
        card.locator('button').last.click(); pg.wait_for_timeout(800)
        print('menu',[x.inner_text() for x in pg.get_by_role('menuitem').all()])
        pg.get_by_role('menuitem').filter(has_text='Delete').first.click(); pg.wait_for_timeout(1000)
        cf=pg.locator('[role=dialog]').last.get_by_role('button',name='Delete')
        if cf.count(): cf.first.click()
        pg.wait_for_timeout(2500)
    print('remaining', pg.get_by_text('expected_result',exact=True).count())
    pg.screenshot(path='ch6/dbg-del.png')
    b.close()
