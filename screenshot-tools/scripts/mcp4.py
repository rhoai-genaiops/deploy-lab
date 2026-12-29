import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'ai-hub/mcp-servers/deployments/user1-canopy'); pg.wait_for_timeout(8000); dismiss(pg)
    print(pg.locator('main').inner_text()[:700])
    tab=pg.get_by_role('tab',name='Deployments').first
    row=pg.locator('main tr, main [role=row]').filter(has_text='canopy-calendar-mcp-server').first
    proj=pg.locator('main').get_by_text('user1-canopy').first
    pg.mouse.move(5,5); boxes(pg,[tab,proj,row]); shot(pg,'ch8/mcp-deployed.png')
    b.close()
