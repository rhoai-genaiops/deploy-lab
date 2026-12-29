import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-test'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('summarization',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Traces',exact=True).first.click(); pg.wait_for_timeout(6000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    pg.mouse.click(920,209); pg.wait_for_timeout(1500); pg.screenshot(path='ch6/dbg-cols.png')
    print(pg.locator('[role=menu], [role=dialog], .pf-v6-c-menu').last.inner_text()[:800])
    pg.keyboard.press('Escape'); pg.get_by_role('button',name='Display').click(); pg.wait_for_timeout(1500); pg.screenshot(path='ch6/dbg-disp.png')
    print('DISP', pg.locator('[role=menu], [role=dialog], .pf-v6-c-menu').last.inner_text()[:800])
    b.close()
