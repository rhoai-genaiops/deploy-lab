import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); print(login(pg,CONSOLE)); pg.wait_for_timeout(6000); print(pg.url)
    pg.screenshot(path='/tmp/shots/sj/w-console.png'); save(c); b.close()
