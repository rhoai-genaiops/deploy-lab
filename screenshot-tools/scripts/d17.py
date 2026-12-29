import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-test?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('button').filter(has_text='Project: user1-test').first])
    shot(pg,'/tmp/shots/sj/ch3/canopy-test-ns.png'); b.close()
