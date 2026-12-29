import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/mcp-servers/catalog'); pg.wait_for_timeout(7000); dismiss(pg)
    s=pg.get_by_placeholder('Search by name, keyword, or description'); s.fill('Redwood'); s.press('Enter'); pg.wait_for_timeout(4000)
    card=pg.locator('main').get_by_text('edu.redwood/calendar-mcp',exact=False).first
    nav=pg.locator('nav').first
    cardbox=card.locator('xpath=ancestor::*[contains(@class,"card")][1]')
    pg.mouse.move(5,5); boxes(pg,[nav.get_by_role('link',name='MCP servers').first, s, cardbox if cardbox.count() else card]); shot(pg,'ch8/mcp-catalog.png')
    card.click(); pg.wait_for_timeout(5000); pg.mouse.move(5,5)
    print(pg.url); pg.screenshot(path='ch8/dbg-mcpd.png'); print(pg.locator('main').inner_text()[:1500])
    print([x.inner_text() for x in pg.locator('main').get_by_role('button').all()][:20])
    b.close()
