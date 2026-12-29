import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(RHOAI+'projects/user1-toolings?section=pipelines-projects'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-t1.png')
    pg.goto(CONSOLE+'pipelines/ns/user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    print(pg.url); pg.screenshot(path='/tmp/shots/sj/w-t2.png')
    nav=pg.locator('nav').first; print(nav.inner_text()[:600])
    b.close()
