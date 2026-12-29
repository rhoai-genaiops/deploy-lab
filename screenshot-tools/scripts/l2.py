from lib import *
import subprocess
POD=subprocess.check_output("KUBECONFIG=/tmp/sj-user1.kubeconfig oc get pods -n user1-canopy -o name | grep canopy-ui | head -1",shell=True,text=True).strip().split('/')[1]
Q1='{ log_type="application", kubernetes_pod_name=~"canopy-backend.*", kubernetes_namespace_name="user1-canopy" }'
Q2='{ log_type="application", kubernetes_pod_name=~"canopy-ui.*", kubernetes_namespace_name="user1-canopy" } |= `🪄🪄🪄🪄` | json'
def runq(pg,q):
    sq=pg.get_by_role('button',name='Show Query')
    if sq.count(): sq.first.click(); pg.wait_for_timeout(800)
    ta=pg.locator('textarea').first; ta.fill(q); pg.wait_for_timeout(300)
    pg.get_by_role('button',name='Run Query').first.click(); pg.wait_for_timeout(6000)
    return ta
with sync_playwright() as p:
    b,c,pg=start(p)
    pg.goto(CONSOLE+'monitoring/logs'); pg.wait_for_timeout(7000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Logs').first.is_visible(): nav.get_by_text('Observe',exact=True).first.click(); pg.wait_for_timeout(800)
    boxes(pg,[nav.locator('button').filter(has_text='Observe').first, nav.get_by_role('link',name='Logs').first]); shot(pg,'ch6/logging1.png')
    boxes(pg,[pg.get_by_role('button',name='Show Query').first]); shot(pg,'ch6/show-query.png')
    ta=runq(pg,Q1)
    boxes(pg,[ta, pg.get_by_role('button',name='Run Query').first]); shot(pg,'ch6/logging2.png')
    pg.goto(CONSOLE+f'k8s/ns/user1-canopy/pods/{POD}/terminal'); pg.wait_for_timeout(8000)
    nav=pg.locator('nav').first
    if not nav.get_by_role('link',name='Pods').first.is_visible(): nav.get_by_text('Workloads',exact=True).first.click(); pg.wait_for_timeout(800)
    tabs=pg.get_by_role('tab').all() or pg.locator('[role=tablist] a, [role=tablist] button').all()
    print([t.inner_text() for t in pg.locator('[role=tablist] *').filter(has_text='Logs').all()][:6])
    term=pg.get_by_role('tab',name='Terminal').first
    if not term.count(): term=pg.get_by_role('link',name='Terminal').first
    boxes(pg,[nav.get_by_role('link',name='Pods').first, term]); shot(pg,'ch6/logging1.1.png')
    agg=pg.get_by_role('tab',name='Aggregated Logs').first
    if not agg.count(): agg=pg.get_by_text('Aggregated Logs',exact=True).first
    agg.click(); pg.wait_for_timeout(7000)
    ta=runq(pg,Q2)
    pg.screenshot(path='ch6/dbg-agg.png')
    boxes(pg,[agg, ta]); shot(pg,'ch6/logging3.png')
    print(pg.locator('main').first.inner_text()[-800:])
