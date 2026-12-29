import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000); dismiss(pg)
    pg.get_by_role('tab',name='RAG').first.click(); pg.wait_for_timeout(1500)
    print(pg.evaluate("[...document.querySelectorAll('input')].map(e=>[e.type,e.id,e.getAttribute('aria-label'),e.getAttribute('aria-labelledby'),e.offsetParent!==null])"))
    b.close()
