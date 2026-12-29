import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
O='/tmp/shots/sj/ch12/'
with sync_playwright() as p:
    b,c,pg=start(p,1500,850)
    pg.goto(RHOAI+'ai-hub/models/registry/user1-registry'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    row=pg.locator('tbody tr',has_text='socratic-model').first
    pg.mouse.move(5,5)
    boxes(pg,[pg.locator('nav a',has_text='Models').first, pg.get_by_role('tab',name='Registry'), row])
    shot(pg,O+'model-registry.png')
    print(row.evaluate("r=>[...r.querySelectorAll('a,button')].map(a=>a.tagName+':'+a.innerText.trim())")); row.locator('a,button',has_text='0.0.1').first.click(); pg.wait_for_timeout(5000)
    ml=pg.get_by_text('Model location',exact=True).first
    ml.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(800)
    uri=pg.get_by_text('oci://image-registry',exact=False).first
    pg.mouse.move(5,5)
    boxes(pg,[pg.get_by_role('tab',name='Details').first if pg.get_by_role('tab',name='Details').count() else ml, uri])
    shot(pg,O+'uri-copy.png')
    b.close()
