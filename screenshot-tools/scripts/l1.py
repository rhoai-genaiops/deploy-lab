from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(CONSOLE+'monitoring/logs'); pg.wait_for_timeout(8000)
    print(pg.url); pg.screenshot(path='ch6/dbg-logs.png')
    print(pg.locator('main, body').first.inner_text()[:1500])
