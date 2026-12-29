import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch11/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'maas/keys-and-subs'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    print(pg.url); pg.screenshot(path=O+'dbg-keys.png')
    print(pg.evaluate("()=>[...document.querySelectorAll('nav a')].map(a=>a.textContent.trim()+' '+a.getAttribute('href'))"))
    b.close()
