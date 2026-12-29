import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(CONSOLE+'topology/ns/user1-canopy?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(10000)
    print(pg.evaluate("""()=>[...document.querySelectorAll('[data-kind]')].map(e=>{const r=e.getBoundingClientRect();return [e.getAttribute('data-kind'),e.getAttribute('data-type'),e.getAttribute('data-id').slice(0,60),Math.round(r.x),Math.round(r.y),Math.round(r.width),Math.round(r.height)]})"""))
    pg.screenshot(path='/tmp/shots/sj/w-topo3.png'); b.close()
