from lib import *
G=f"https://canopy-grafana-route-user1-toolings.{D}"
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(G+'/d/canopy-backend-metrics-user1-toolings/canopy-backend-metrics-dashboard?from=now-6h&to=now&theme=light'); pg.wait_for_timeout(9000)
    lab=pg.get_by_text('datasource',exact=True).first
    sel=pg.get_by_text('UWM Prometheus',exact=True).first
    bl=lab.bounding_box(); bs=sel.bounding_box()
    class R:
        def bounding_box(s): return {'x':bl['x']-8,'y':min(bl['y'],bs['y'])-8,'width':bs['x']+bs['width']+40-bl['x'],'height':max(bl['height'],bs['height'])+16}
    boxes(pg,[R()]); shot(pg,'ch6/dashboard-ds.png')
