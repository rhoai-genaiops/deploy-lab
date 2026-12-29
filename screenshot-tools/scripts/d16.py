import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-test?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    print({k:(round(v['x']),round(v['y']),round(v['w']),round(v['h'])) for k,v in topo_items(pg).items()})
    pg.screenshot(path='/tmp/shots/sj/w-test.png'); b.close()
