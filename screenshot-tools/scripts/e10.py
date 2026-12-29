import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
T=RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(T); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200)
    print('nav visible:', pg.locator('nav').first.is_visible())
    pg.mouse.move(5,5); boxes(pg,[pg.locator('main [role=row]').filter(has_text='Tea preparation').first]); shot(pg,'/tmp/shots/sj/ch4/traces.png')
    pg.locator('main [role=row]').filter(has_text='Tea preparation').first.get_by_text('Tea preparation',exact=False).first.click(); pg.wait_for_timeout(5000); pg.mouse.move(700,5)
    pg.screenshot(path='/tmp/shots/sj/ch4/mlflow-trace-3.png')
    a=pg.get_by_role('button',name='Assess'); boxes(pg,[a]); shot(pg,'/tmp/shots/sj/ch4/show-assessments.png')
    a.click(); pg.wait_for_timeout(1500); pg.get_by_role('button',name='Add expectation').click(); pg.wait_for_timeout(1500)
    nm=pg.locator('#downshift-0-input'); nm.fill('length'); nm.press('Enter'); pg.wait_for_timeout(400)
    pg.get_by_text('Boolean',exact=True).first.click(); pg.wait_for_timeout(500); pg.get_by_role('option',name='Number').first.click(); pg.wait_for_timeout(500)
    val=pg.get_by_text('Value',exact=True).last.locator('xpath=following::input[1]'); val.fill('200')
    rat=pg.get_by_text('Rationale',exact=True).last.locator('xpath=following::textarea[1]'); rat.fill('Summaries should stay under 200 characters')
    cr=pg.get_by_role('button',name='Create',exact=True).last
    panel=pg.get_by_text('Expectations',exact=True).last
    class Form:
        def bounding_box(s):
            a=pg.get_by_text('Name',exact=True).last.bounding_box(); z=cr.bounding_box(); x=min(a['x'],z['x'])-6
            return {'x':x,'y':a['y']-6,'width':z['x']+z['width']-x+6,'height':z['y']+z['height']-a['y']+12}
    boxes(pg,[Form()]); shot(pg,'/tmp/shots/sj/ch4/expectation.png')
    cr.click(); pg.wait_for_timeout(2500); pg.screenshot(path='/tmp/shots/sj/w-after-exp.png')
    c.storage_state(path=STATE); b.close()
