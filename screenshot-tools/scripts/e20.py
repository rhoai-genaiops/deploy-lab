import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
U=RHOAI+'observe-and-monitor/agent-traces/1/evaluation-runs?workflowType=genai&workspace=user1-canopy&selectedRunUuid=43aaeae7131c4278bfac834b6e4e3ac7'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(U); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1500); pg.mouse.move(5,5)
    m=pg.locator('main').get_by_text('Evaluation runs',exact=True).first
    row=pg.locator('main [role=row], main tr').filter(has_text='resilient').first
    boxes(pg,[m,row]); shot(pg,'/tmp/shots/sj/ch4/eval-runs.png')
    print([f.url[:90] for f in pg.frames]); print(pg.get_by_text('Tea preparation involves').count())
    pg.get_by_text('Tea preparation involves',exact=False).last.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    pg.screenshot(path='/tmp/shots/sj/w-er3.png')
    print(pg.locator('body').inner_text()[-1500:])
    b.close()
