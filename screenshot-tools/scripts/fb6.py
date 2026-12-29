import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
from fb3 import open_list
with sync_playwright() as p:
    b,c,pg=start(p); open_list(pg)
    pg.locator('main [role=row]').nth(1).get_by_text('Collecting constant',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    pg.get_by_role('button',name='Assess').first.click(); pg.wait_for_timeout(2500)
    pg.get_by_role('button',name='Add to dataset').click(); pg.wait_for_timeout(3000)
    pg.get_by_role('button',name='Create dataset').click(); pg.wait_for_timeout(2000)
    d2=pg.locator('[role=dialog]').last; inp=d2.locator('input').first; inp.fill('eval'); pg.wait_for_timeout(500)
    boxes(pg,[inp, d2.get_by_role('button',name='Create',exact=True)]); shot(pg,'ch6/mlflow-add-trace-evals-2.png')
    d2.get_by_role('button',name='Cancel').click(); pg.wait_for_timeout(1500)
    if not pg.locator('[role=dialog]').filter(has_text='Export traces').count():
        pg.get_by_role('button',name='Add to dataset').click(); pg.wait_for_timeout(3000)
    d=pg.locator('[role=dialog]').filter(has_text='Export traces').last
    cb=d.get_by_role('checkbox').last; cb.check(force=True); pg.wait_for_timeout(600)
    ev=d.get_by_text('eval',exact=True).last; e1=cb.bounding_box(); e2=ev.bounding_box()
    class Row:
        def bounding_box(s):
            x=e1['x']; y=min(e1['y'],e2['y']); return {'x':x,'y':y,'width':260,'height':max(e1['height'],e2['height'])}
    boxes(pg,[Row(), d.get_by_role('button',name='Export')]); shot(pg,'ch6/mlflow-add-trace-evals-3.png')
    b.close()
