import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-test'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('student-assistant',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Traces',exact=True).first.click(); pg.wait_for_timeout(6000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    rows=pg.locator('main [role=row]'); print(rows.count(), [r.inner_text()[:80].replace('\n',' | ') for r in rows.all()[1:5]])
    row=rows.filter(has_text='quantum').first
    row.get_by_text('quantum',exact=False).first.click(); pg.wait_for_timeout(7000); pg.mouse.move(700,5)
    print(pg.locator('[role=dialog], body').last.inner_text()[:800])
    pg.screenshot(path='ch8/dbg-at.png'); b.close()
