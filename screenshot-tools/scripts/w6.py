import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from w3 import open_wiz
from w5 import step3
with sync_playwright() as p:
    b,c,pg=start(p); open_wiz(pg); step3(pg, shots=False)
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(3000)
    ta=pg.locator('#runtime-args-textarea'); ta.fill('--max-model-len=2048\n--gpu-memory-utilization=0.5'); pg.wait_for_timeout(500)
    ta.scroll_into_view_if_needed(); pg.mouse.move(5,5)
    route=pg.locator('#alt-form-checkbox-route'); auth=pg.locator('#alt-form-checkbox-auth')
    print('route',route.is_checked(),'auth',auth.is_checked())
    ma=pg.locator('main').get_by_text('Model access',exact=True).first
    class R:
        def bounding_box(s):
            a=ma.bounding_box(); z=auth.bounding_box(); return {'x':a['x']-6,'y':a['y']-6,'width':1050-a['x'],'height':z['y']+z['height']-a['y']+40}
    boxes(pg,[R(),ta]); shot(pg,'ch9/tiny-args.png')
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(3000); pg.mouse.move(5,5)
    print(pg.locator('main').inner_text()[pg.locator('main').inner_text().find('Review',100):][:1500])
    dep=pg.get_by_role('button',name='Deploy model')
    print('deploy btn', dep.count())
    boxes(pg,[dep] if dep.count() else []); shot(pg,'ch9/tiny-review.png')
    pg.set_viewport_size({'width':1500,'height':1800}); pg.wait_for_timeout(800); pg.screenshot(path='ch9/dbg-review-full.png'); pg.set_viewport_size({'width':1500,'height':850})
    dep.click(); pg.wait_for_timeout(8000); print(pg.url); pg.screenshot(path='ch9/dbg-afterdeploy.png')
    b.close()
