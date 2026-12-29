import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from fb3 import open_list
with sync_playwright() as p:
    b,c,pg=start(p); open_list(pg)
    pg.locator('main [role=row]').nth(1).get_by_text('Collecting constant',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    a=pg.get_by_role('button',name='Assess').first; a.click(); pg.wait_for_timeout(2500); pg.mouse.move(700,5)
    us=pg.get_by_text('user_satisfaction',exact=True).last
    ub=us.bounding_box(); fb=pg.get_by_text('False',exact=True).last.bounding_box()
    class F:
        def bounding_box(s): return {'x':ub['x']-12,'y':ub['y']-10,'width':1490-ub['x']+12-8,'height':fb['y']+fb['height']+14-ub['y']}
    boxes(pg,[F()]); shot(pg,'ch6/mlflow-trace-feedback.png')
    pg.get_by_role('button',name='Add expectation').click(); pg.wait_for_timeout(1500)
    nm=pg.locator('[id^=downshift][id$=-input]').last; nm.fill('expected_result'); nm.press('Enter'); pg.wait_for_timeout(500)
    print('types',[x.inner_text() for x in pg.get_by_role('button').filter(has_text='Boolean').all()], [x.inner_text() for x in pg.get_by_role('button').filter(has_text='String').all()])
    if pg.get_by_text('Boolean',exact=True).count():
        pg.get_by_text('Boolean',exact=True).first.click(); pg.wait_for_timeout(500); pg.get_by_role('option',name='String').first.click(); pg.wait_for_timeout(500)
    val=pg.get_by_text('Value',exact=True).last.locator('xpath=following::input[1] | following::textarea[1]').first
    val.fill('Gathering user feedback continuously helps teams build the right product, catch issues early and prioritize real needs.')
    cr=pg.get_by_role('button',name='Create',exact=True).last
    class Form:
        def bounding_box(s):
            a=pg.get_by_text('Name',exact=True).last.bounding_box(); z=cr.bounding_box(); x=min(a['x'],z['x'])-6
            return {'x':x,'y':a['y']-6,'width':1490-x-6,'height':z['y']+z['height']-a['y']+12}
    ad=pg.get_by_role('button',name='Add to dataset')
    boxes(pg,[Form(),ad]); shot(pg,'ch6/mlflow-add-trace-expectation-evals.png')
    cr.click(); pg.wait_for_timeout(3000); pg.screenshot(path='ch6/dbg-afterexp.png')
    ad.click(); pg.wait_for_timeout(2500)
    d=pg.locator('[role=dialog]').last; print('DLG', d.inner_text()[:600])
    if not d.get_by_text('eval',exact=True).count():
        pg.get_by_role('button',name='Create dataset').click(); pg.wait_for_timeout(2000)
        d=pg.locator('[role=dialog]').last; inp=d.locator('input').first; inp.fill('eval'); pg.wait_for_timeout(500)
        boxes(pg,[inp, d.get_by_role('button',name='Create',exact=True)]); shot(pg,'ch6/mlflow-add-trace-evals-2.png')
        d.get_by_role('button',name='Create',exact=True).click(); pg.wait_for_timeout(3000)
    d=pg.locator('[role=dialog]').last
    cbs=d.get_by_role('checkbox'); print('cbs',cbs.count(),[x.get_attribute('aria-label') for x in cbs.all()])
    cb=cbs.last; cb.check(force=True); pg.wait_for_timeout(600)
    ev=d.get_by_text('eval',exact=True).last; e1=cb.bounding_box(); e2=ev.bounding_box()
    class Row:
        def bounding_box(s):
            x=min(e1['x'],e2['x']); y=min(e1['y'],e2['y']); return {'x':x,'y':y,'width':max(e1['x']+e1['width'],e2['x']+e2['width'])-x,'height':max(e1['y']+e1['height'],e2['y']+e2['height'])-y}
    row=Row()
    ex=d.get_by_role('button',name='Export'); boxes(pg,[row,ex]); shot(pg,'ch6/mlflow-add-trace-evals-3.png')
    ex.click(); pg.wait_for_timeout(3000); pg.screenshot(path='ch6/dbg-exported.png')
    b.close()
