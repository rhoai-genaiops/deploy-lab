import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p,1500,1100); pg.goto(RHOAI+'projects/user1-canopy/spawner'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(4000)
    print(pg.evaluate("""()=>[...document.querySelectorAll('*')].filter(e=>e.children.length==0 && /Select one/.test(e.textContent||e.placeholder||'')).map(e=>e.tagName+'|'+e.className+'|'+(e.closest('button')?'inbutton':'')+'|'+(e.placeholder||''))"""))
    print(pg.evaluate("""()=>[...document.querySelectorAll('input[placeholder]')].map(e=>e.placeholder)"""))
    b.close()
