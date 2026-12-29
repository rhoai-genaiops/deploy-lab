import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); pg.goto(RHOAI+'observe-and-monitor/agent-traces?workspace=user1-test'); pg.wait_for_load_state('load'); pg.wait_for_timeout(7000); dismiss(pg)
    pg.locator('main').get_by_text('information-search',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.locator('main').get_by_text('Traces',exact=True).first.click(); pg.wait_for_timeout(5000)
    pg.mouse.click(38,30); pg.wait_for_timeout(1200); pg.mouse.move(5,5)
    row=pg.locator('main [role=row]').filter(has_text='total credits').first
    row.get_by_text('total credits',exact=False).first.click(); pg.wait_for_timeout(6000); pg.mouse.move(700,5)
    spans=pg.get_by_text('Spans',exact=True).first
    sb=spans.bounding_box(); cb=pg.get_by_text('Completions',exact=True).last.bounding_box()
    class R:
        def bounding_box(s): return {'x':sb['x']-4,'y':sb['y']-8,'width':425-sb['x']+140,'height':cb['y']+cb['height']+24-sb['y']}
    boxes(pg,[R()]); shot(pg,'ch6/trace-timeline.png')
    pg.get_by_text('Completions',exact=True).last.click(); pg.wait_for_timeout(3000); pg.mouse.move(700,5)
    span=pg.get_by_text('Completions',exact=True).first
    ml=pg.get_by_text('model',exact=True).first; mv=pg.get_by_text('llama32',exact=True).nth(1)
    a=ml.bounding_box(); v=mv.bounding_box()
    class M:
        def bounding_box(s): return {'x':a['x'],'y':a['y'],'width':max(a['width'],v['width'])+20,'height':v['y']+v['height']-a['y']}
    hdr=pg.get_by_text('Completions',exact=True).last
    boxes(pg,[span,M()]); shot(pg,'ch6/model-name-completions.png')
    pg.mouse.click(435,72); pg.wait_for_timeout(3000); pg.mouse.move(700,5)
    class B:
        def __init__(s,r): s.r=r
        def bounding_box(s): return s.r
    boxes(pg,[B({'x':421,'y':60,'width':28,'height':26}), B({'x':150,'y':88,'width':285,'height':154})]); shot(pg,'ch6/timeline-breakdown.png')
    b.close()
