import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/mcp-servers/catalog/241?q=Redwood'); pg.wait_for_timeout(7000); dismiss(pg)
    dep=pg.get_by_role('button',name='Deploy MCP server')
    tools=pg.locator('main').get_by_text('Tools',exact=True).first
    pg.mouse.move(5,5); boxes(pg,[dep,TextBox(tools)]); shot(pg,'ch8/mcp-catalog-details.png')
    dep.click(); pg.wait_for_timeout(5000); pg.mouse.move(5,5)
    print(pg.url); pg.screenshot(path='ch8/dbg-mcpdep.png'); print(pg.locator('main, [role=dialog]').last.inner_text()[:1500])
    print([(i.get_attribute('id'),i.get_attribute('type'),i.get_attribute('aria-label')) for i in pg.locator('input, textarea').all()][:15])
    b.close()
