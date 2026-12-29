import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    al=pg.get_by_text('Aliases:',exact=True).first
    pen=al.locator('xpath=following::button[1]')
    a=al.bounding_box(); z=pen.bounding_box()
    class Both:
        def bounding_box(s): return {'x':a['x'],'y':min(a['y'],z['y'])-4,'width':z['x']+z['width']-a['x'],'height':max(a['height'],z['height'])+8}
    nav=pg.locator('nav').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Prompts').first,200),Both()],pad=6); shot(pg,'ch6/champ-prompt.png')
    b.close()
