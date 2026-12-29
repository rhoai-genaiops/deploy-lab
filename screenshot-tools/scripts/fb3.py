import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def open_list(pg):
    pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-test'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('summarization',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Traces',exact=True).first.click(); pg.wait_for_timeout(6000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
if __name__=='__main__':
  with sync_playwright() as p:
      b,c,pg=start(p,w=2000,h=900); open_list(pg)
      hdr=pg.locator('main [role=columnheader], main th').filter(has_text='user_satisfaction').first
      hb=hdr.bounding_box(); rows=pg.locator('main [role=row]').all()
      last=None
      for r in rows[1:4]: last=r.bounding_box()
      class Col:
          def bounding_box(s): return {'x':hb['x'],'y':hb['y'],'width':hb['width'],'height':last['y']+last['height']-hb['y']}
      boxes(pg,[Col()]); shot(pg,'ch6/mlflow-trace-feedback-2.png')
      b.close()
      b,c,pg=start(p); open_list(pg)
      pg.locator('main [role=row]').nth(1).get_by_text('Collecting constant',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
      pg.get_by_role('button',name='Assess').first.click(); pg.wait_for_timeout(3000); pg.mouse.move(700,5)
      pg.screenshot(path='ch6/dbg-assess.png')
      print(pg.locator('body').inner_text()[-1500:])
      b.close()
