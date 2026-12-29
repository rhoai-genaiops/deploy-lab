import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
T=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'
TR=T+'&traceId=tr-fb704c828cb6796c6812340391741a3c'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(TR); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(800)  # close drawer to reach the hamburger
    collapse_nav(pg); pg.goto(TR); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(6000); pg.mouse.move(5,5)
    pg.screenshot(path='/tmp/shots/sj/ch4/mlflow-trace-3.png')
    a=pg.get_by_role('button',name='Assess'); boxes(pg,[a]); shot(pg,'/tmp/shots/sj/ch4/show-assessments.png')
    a.click(); pg.wait_for_timeout(1500); pg.get_by_role('button',name='Add expectation').click(); pg.wait_for_timeout(1500)
    nm=pg.locator('#downshift-0-input'); nm.fill('length'); nm.press('Enter'); pg.wait_for_timeout(500)
    pg.get_by_role('combobox').filter(has_text='Boolean').first.click() if pg.get_by_role('combobox').filter(has_text='Boolean').count() else pg.get_by_text('Boolean',exact=True).first.click()
    pg.wait_for_timeout(600); print([o.inner_text() for o in pg.get_by_role('option').all()])
    pg.get_by_role('option',name='Number').first.click(); pg.wait_for_timeout(600)
    print([(i.get_attribute('type'),i.get_attribute('placeholder')) for i in pg.locator('[class*="ssessment"] input, [class*="ssessment"] textarea').all()])
    pg.screenshot(path='/tmp/shots/sj/w-exp2.png')
    b.close()
