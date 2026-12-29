import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch12/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'ai-hub/models/registry'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    print(pg.url); print(pg.locator('main').inner_text()[:800])
    pg.screenshot(path=O+'dbg-reg.png')
    b.close()
