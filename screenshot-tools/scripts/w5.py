import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from w3 import open_wiz, dump
def step3(pg, shots=True):
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Next',exact=True).click(); pg.wait_for_timeout(3000)
    nm=pg.locator('#model-deployment-name'); nm.fill('tinyllama'); pg.wait_for_timeout(800)
    er=pg.get_by_text('Edit resource name',exact=True).first
    if shots: pg.mouse.move(5,5); boxes(pg,[nm,er]); shot(pg,'ch9/tinyllama-name.png')
    er.click(); pg.wait_for_timeout(1000)
    ins=[i for i in pg.locator('main input[type=text]').all() if i.is_visible()]
    print('text inputs', [(i.get_attribute('id'), i.input_value()) for i in ins])
    rn=[i for i in ins if 'tinyllamatinyllama' in i.input_value()][0]; rn.fill('tinyllama'); pg.wait_for_timeout(600)
    if shots: pg.mouse.move(5,5); boxes(pg,[rn]); shot(pg,'ch9/tinyllama-name2.png')
    pg.get_by_text('Customize resource requests and limits').click(); pg.wait_for_timeout(1000)
    nums=pg.locator('main input[aria-label="Input"]')
    for i,v in enumerate(['3','4','6','8']): nums.nth(i).fill(v); pg.wait_for_timeout(200)
    pg.locator('body').click(position={'x':5,'y':500}); pg.wait_for_timeout(500)
    print('nums', [n.input_value() for n in nums.all()])
    if shots:
        nums.nth(0).scroll_into_view_if_needed(); pg.mouse.move(5,5)
        a=nums.nth(0).bounding_box(); z=nums.nth(3).bounding_box()
        class R:
            def bounding_box(s): return {'x':a['x']-150,'y':a['y']-40,'width':(z['x']+z['width'])-(a['x']-150)+60,'height':z['y']+z['height']-a['y']+70}
        boxes(pg,[R()]); shot(pg,'ch9/tiny-resources.png')
    pg.get_by_test_id('serving-runtime-template-selection-toggle').click(); pg.wait_for_timeout(1200)
    pg.locator('[role=menuitem], [role=option], .pf-v6-c-menu__item').filter(has_text='vLLM CPU (x86) ServingRuntime').first.click(); pg.wait_for_timeout(1000)
    if shots:
        t=pg.get_by_test_id('serving-runtime-template-selection-toggle'); t.scroll_into_view_if_needed(); pg.mouse.move(5,5)
        boxes(pg,[t]); shot(pg,'ch9/tiny-deploy.png')
if __name__=='__main__':
  with sync_playwright() as p:
    b,c,pg=start(p); open_wiz(pg); step3(pg)
    nx=pg.get_by_role('button',name='Next',exact=True); print('next', nx.is_enabled()); nx.click(); pg.wait_for_timeout(3000)
    pg.set_viewport_size({'width':1500,'height':1300}); dump(pg,'s4'); b.close()
