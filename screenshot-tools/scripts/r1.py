import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-pg1.png'); print(pg.locator('main').inner_text()[:800])
    b.close()
