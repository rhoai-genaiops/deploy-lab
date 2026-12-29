import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/evaluation-runs?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(8000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1500)
    pg.locator('main').get_by_text('summary_tests_test').first.click(); pg.wait_for_timeout(7000); pg.mouse.move(5,5)
    m=Wide(pg.locator('main').get_by_text('Evaluation runs',exact=True).first,150)
    row=pg.locator('main [role=row], main tr').filter(has_text='summary_tests_test').first
    boxes(pg,[m,row]); shot(pg,'/tmp/shots/sj/ch4/summary_eval.png'); b.close()
