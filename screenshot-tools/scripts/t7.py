import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'gen-ai-studio/prompts?workspace=user1-toolings'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_role('link',name='summarization').first.click(); pg.wait_for_timeout(5000)
    print(pg.locator('main').get_by_text('Viewing version').first.inner_text())
    al=pg.get_by_text('Aliases:',exact=True).first
    add=al.locator('xpath=following::button[normalize-space()="Add"][1]')
    class Both:
        def bounding_box(s):
            a=al.bounding_box(); d=add.bounding_box(); x=a['x']; y=min(a['y'],d['y']); return {'x':x,'y':y,'width':d['x']+d['width']-x,'height':max(a['y']+a['height'],d['y']+d['height'])-y}
    nav=pg.locator('nav').first
    pg.mouse.move(5,5); boxes(pg,[Wide(nav.get_by_role('link',name='Prompts').first,200),Both()],pad=6); shot(pg,'/tmp/shots/sj/ch4/add-alias.png')
    add.click(); pg.wait_for_timeout(1500)
    dlg=pg.locator('[role=dialog]').last; inp=dlg.locator('input').first; inp.fill('prod'); inp.press('Enter'); pg.wait_for_timeout(1000)
    sv=dlg.get_by_role('button',name='Save aliases')
    print(dlg.inner_text()[:400])
    boxes(pg,[Wide(inp,500),sv]); shot(pg,'/tmp/shots/sj/ch4/add-alias-2.png')
    sv.click(); pg.wait_for_timeout(3000); b.close()
