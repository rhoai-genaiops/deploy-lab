import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
class Clip:
    def __init__(s,l): s.l=l
    def bounding_box(s):
        b=s.l.bounding_box(); b['width']=min(b['width'],1488-b['x']); return b
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces/1/traces?workflowType=genai&workspace=user1-canopy'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    boxes(pg,[Wide(pg.locator('main').get_by_text('Traces',exact=True).first,150)]); shot(pg,'/tmp/shots/sj/ch4/mlflow-traces-2.png')
    boxes(pg,[Clip(pg.locator('main [role=row]').filter(has_text='Tea preparation').first)]); shot(pg,'/tmp/shots/sj/ch4/traces.png')
    b.close()
