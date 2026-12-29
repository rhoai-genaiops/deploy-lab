import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p,1500,850); pg.goto(CONSOLE+'helm-releases/ns/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    pg.screenshot(path='/tmp/shots/sj/ch9/dbg-helm.png')
    print(pg.evaluate("()=>[...document.querySelectorAll('a')].map(a=>a.textContent.trim()).filter(t=>t.includes('canopy'))"))
    print(pg.evaluate("()=>[...document.querySelectorAll('[role=row], tr')].length"))
    b.close()
