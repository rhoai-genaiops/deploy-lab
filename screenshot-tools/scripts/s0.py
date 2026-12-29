import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); print('idps',login(pg,RHOAI)); pg.wait_for_timeout(4000); pg.screenshot(path='/tmp/shots/sj/w-rhoai-home.png'); print(pg.url)
    save(c); b.close()
