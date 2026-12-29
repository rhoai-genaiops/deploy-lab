import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('summarization',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Evaluation runs',exact=True).first.click(); pg.wait_for_timeout(6000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    cbs=pg.locator('main input[type=checkbox]')
    cbs.nth(0).check(force=True); cbs.nth(2).check(force=True); pg.wait_for_timeout(800)
    act=pg.get_by_role('button',name='Actions').first; act.click(); pg.wait_for_timeout(1000)
    print([x.inner_text() for x in pg.get_by_role('menuitem').all()])
    cmp=pg.get_by_role('menuitem').filter(has_text='Compare').first
    ev=pg.locator('main').get_by_text('Evaluation runs',exact=True).first
    boxes(pg,[TextBox(ev),cbs.nth(0),cbs.nth(2),cmp],pad=4); shot(pg,'ch6/compare-eval-runs.png')
    cmp.click(); pg.wait_for_timeout(6000); pg.screenshot(path='ch6/dbg-cmp.png'); print(pg.url)
    b.close()
