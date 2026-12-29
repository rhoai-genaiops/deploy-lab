import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI); pg.wait_for_timeout(6000); dismiss(pg)
    nav=pg.locator('nav').first
    nav.get_by_text('AI hub',exact=True).first.click(); pg.wait_for_timeout(800)
    print(nav.inner_text())
    l=nav.get_by_role('link',name='MCP servers')
    if l.count(): l.first.click(); pg.wait_for_timeout(6000); print(pg.url); pg.screenshot(path='ch8/dbg-mcpcat.png'); print(pg.locator('main').inner_text()[:1000])
    b.close()
