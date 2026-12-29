import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
Q='Use the weather tool to get the forecast for Raleigh, North Carolina (latitude 35.78, longitude -78.64).'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pg.get_by_role('tab',name='MCP').first.click(); pg.wait_for_timeout(2500)
    row=pg.locator('tr, [role=row]').filter(has_text='Weather-MCP-Server').first
    cb=row.locator('input[type=checkbox]').first; cb.check(force=True); pg.wait_for_timeout(4000)
    print(pg.locator('main').inner_text()[-600:])
    dl=pg.locator('[role=dialog]')
    if dl.count():
        sv=dl.last.get_by_role('button',name='Save'); sv.click(); pg.wait_for_timeout(2000)
    pg.screenshot(path='ch8/dbg-mcp2.png')
    box=pg.get_by_placeholder('Send a message...'); box.fill(Q); box.press('Enter'); pg.wait_for_timeout(40000)
    um=pg.locator('main').get_by_text(Q,exact=True).last; um.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.wait_for_timeout(800); pg.mouse.move(5,5)
    tab=pg.get_by_role('tab',name='MCP').first
    tc=pg.get_by_text('1 tool called').last
    boxes(pg,[tab,row,um]+([tc] if tc.is_visible() else [])); shot(pg,'ch8/playground-weather-mcp.png')
    b.close()
