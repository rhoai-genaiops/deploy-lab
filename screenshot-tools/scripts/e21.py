import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
U=RHOAI+'observe-and-monitor/agent-traces/1/evaluation-runs?workflowType=genai&workspace=user1-canopy'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1500)
    pg.locator('main').get_by_text('resilient-ray-254').first.click(); pg.wait_for_timeout(7000); pg.mouse.move(5,5)
    print(pg.url, pg.get_by_text('Tea preparation').count())
    m=Wide(pg.locator('main').get_by_text('Evaluation runs',exact=True).first,150)
    row=pg.locator('main [role=row], main tr').filter(has_text='resilient').first
    boxes(pg,[m,row]); shot(pg,'/tmp/shots/sj/ch4/eval-runs.png')
    pg.get_by_text('Tea preparation involves').last.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    pg.get_by_role('button',name='Assess').click(); pg.wait_for_timeout(2500); pg.mouse.move(700,5)
    pg.mouse.click(1650*0.75,263*0.75); pg.wait_for_timeout(1200); pg.mouse.move(700,5)
    class R:
        def bounding_box(s):
            a=pg.get_by_text('summary_quality',exact=True).last.bounding_box(); z=pg.get_by_text('is_concise',exact=True).last.locator('xpath=ancestor::*[.//button][1]').bounding_box()
            return {'x':1210,'y':a['y']-14,'width':1490-1210,'height':z['y']+z['height']-a['y']+62}
    boxes(pg,[R()]); shot(pg,'/tmp/shots/sj/ch4/eval-runs-2.png')
    b.close()
