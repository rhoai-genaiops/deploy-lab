import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/playground/user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000)
    e=pg.get_by_label('temperature input field'); bb=e.bounding_box(); pg.screenshot(path='/tmp/shots/sj/w-t.png',clip={'x':bb['x'],'y':bb['y'],'width':bb['width'],'height':bb['height']})
    b.close()
