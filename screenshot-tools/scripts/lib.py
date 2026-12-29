from playwright.sync_api import sync_playwright
D="apps.ocp.sjwz6.sandbox5492.opentlc.com"
RHOAI=f"https://rh-ai.{D}/"; CONSOLE=f"https://console-openshift-console.{D}/"
RED="#E8412C"; STATE="/tmp/shots/sj/state.json"
import os
def start(p, w=1500, h=850):
    b=p.chromium.launch(args=['--lang=en-US'],env={**os.environ,'LANG':'en_US.UTF-8','LC_ALL':'en_US.UTF-8'})
    kw=dict(viewport={'width':w,'height':h},device_scale_factor=2,color_scheme='light',ignore_https_errors=True,locale='en-US',timezone_id='Europe/Amsterdam')
    if os.path.exists(STATE): kw['storage_state']=STATE
    c=b.new_context(**kw); return b,c,c.new_page()
def login(pg, url):
    pg.goto(url); pg.wait_for_load_state('load'); pg.wait_for_timeout(3000)
    if 'oauth-openshift' in pg.url:
        links=pg.locator('a').all()
        names=[l.inner_text() for l in links]
        if not pg.locator('#inputUsername').count():
            for l in links:
                if 'htpasswd' in l.inner_text().lower() and 'admin' not in l.inner_text().lower(): l.click(); break
            pg.wait_for_load_state('load')
        pg.fill('#inputUsername','user1'); pg.fill('#inputPassword',open('/tmp/sj-u1pw').read()); pg.click('button[type=submit]')
        pg.wait_for_load_state('load'); pg.wait_for_timeout(6000)
        return names
def save(c): c.storage_state(path=STATE)
def dismiss(pg):
    for txt in ['Close','Skip tour','Not now']:
        try:
            m=pg.locator('.pf-v6-c-modal-box, .pf-v5-c-modal-box').first
            if m.count() and m.is_visible():
                m.get_by_text(txt,exact=True).first.click(timeout=2000); pg.wait_for_timeout(500)
        except Exception: pass
def boxes(pg, locs, pad=5):
    for l in locs:
        bb=l.bounding_box()
        pg.evaluate("""([x,y,w,h,pad,c])=>{const d=document.createElement('div');d.className='__shotbox';
        Object.assign(d.style,{position:'fixed',left:(x-pad)+'px',top:(y-pad)+'px',width:(w+2*pad)+'px',height:(h+2*pad)+'px',
        border:'3px solid '+c,borderRadius:'3px',zIndex:2147483647,pointerEvents:'none',boxSizing:'border-box'});document.body.appendChild(d)}""",
        [bb['x'],bb['y'],bb['width'],bb['height'],pad,RED])
def fixnum(pg):
    pg.evaluate("document.querySelectorAll('input[type=number]').forEach(e=>{const v=e.value;e.type='text';e.value=v})")
def shot(pg, path, clip=None):
    fixnum(pg); pg.screenshot(path=path, clip=clip); pg.evaluate("document.querySelectorAll('.__shotbox').forEach(e=>e.remove())")
class TextBox:
    def __init__(self,loc): self.loc=loc
    def bounding_box(self):
        return self.loc.evaluate("e=>{const g=document.createRange();g.selectNodeContents(e);const b=g.getBoundingClientRect();return {x:b.x,y:b.y,width:b.width,height:b.height}}")

def topo_items(pg):
    """key -> bbox for helm releases (named after their workload), app groups and standalone workloads."""
    return pg.evaluate("""()=>{
      const all=[...document.querySelectorAll('[data-kind="node"]')].map(e=>{const r=e.getBoundingClientRect();
        const txt=[...e.querySelectorAll('text')].map(x=>x.textContent.trim()).filter(Boolean);
        return {t:e.getAttribute('data-type'),id:e.getAttribute('data-id'),x:r.x,y:r.y,w:r.width,h:r.height,txt}}).filter(n=>n.w>40);
      const inside=(a,b)=>{const cx=a.x+a.w/2, cy=a.y+a.h/2; return cx>b.x&&cx<b.x+b.w&&cy>b.y&&cy<b.y+b.h};
      const groups=all.filter(n=>(n.t==='helm-release'&&n.h>=80)||n.t==='part-of');
      const out={};
      for(const g of groups){
        const inner=all.filter(n=>(n.t==='workload'||n.t==='helm-workload')&&inside(n,g));
        const name=g.t==='part-of'? g.id : (inner.length? inner[0].txt.slice(-1)[0] : g.id);
        const k=g.t+':'+name; if(!out[k]||out[k].w*out[k].h<g.w*g.h) out[k]=g;
      }
      for(const n of all.filter(n=>n.t==='workload')){
        if(groups.some(g=>inside(n,g))) continue;
        const k='workload:'+n.txt.slice(-1)[0]; if(!out[k]||out[k].w*out[k].h<n.w*n.h) out[k]=n;
      }
      return out;}""")

def topo_arrange(pg, targets, settle=600):
    """targets: list of (substring of key, (cx, cy)) in CSS px; drags each item so its centre lands there."""
    for sub,(tx,ty) in targets:
        items=topo_items(pg); key=next((k for k in items if sub in k), None)
        if not key: print('topo: not found', sub, list(items)); continue
        it=items[key]
        if it['t']=='helm-release':
            gx,gy=it['x']+14,it['y']+14            # dashed square: grab its corner, not the workload inside
            dx,dy=tx-(it['x']+it['w']/2), ty-(it['y']+it['h']/2)
        elif it['t']=='part-of':
            gx,gy=it['x']+it['w']/2,it['y']+12     # rounded group: grab the top edge
            dx,dy=tx-(it['x']+it['w']/2), ty-(it['y']+it['h']/2)
        else:
            gx,gy=it['x']+it['w']/2,it['y']+it['h']*0.35
            dx,dy=tx-gx, ty-gy
        pg.mouse.move(gx,gy); pg.mouse.down(); pg.mouse.move(gx+dx/2,gy+dy/2,steps=8); pg.mouse.move(gx+dx,gy+dy,steps=8); pg.mouse.up()
        pg.wait_for_timeout(settle)

def topo_ready(pg, ns, pan=(35,-35)):
    """Open Topology for ns, fit to screen, nudge the graph away from the zoom controls."""
    pg.goto(CONSOLE+f'topology/ns/{ns}?view=graph'); pg.wait_for_load_state('load'); pg.wait_for_timeout(9000)
    for t in ['Skip tour']:
        try: pg.get_by_role('button',name=t).first.click(timeout=1500)
        except Exception: pass
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500)
    if pan:
        sx,sy=1400,280; pg.mouse.move(sx,sy); pg.mouse.down(); pg.mouse.move(sx+pan[0],sy+pan[1],steps=10); pg.mouse.up(); pg.wait_for_timeout(800)
    pg.mouse.move(5,5); pg.wait_for_timeout(400)

def topo_box(it, extra_h=60):
    class R:
        def bounding_box(s): return {'x':it['x'],'y':it['y'],'width':it['w'],'height':it['h']+extra_h}
    return R()

class Wide:
    """Box the nearest ancestor of `loc` that is at least `minw` px wide (e.g. a whole input group)."""
    def __init__(self, loc, minw=300): self.loc=loc; self.minw=minw
    def bounding_box(self):
        return self.loc.evaluate("(e,m)=>{let n=e; while(n && n.getBoundingClientRect().width<m) n=n.parentElement; const b=(n||e).getBoundingClientRect(); return {x:b.x,y:b.y,width:b.width,height:b.height}}", self.minw)

def collapse_nav(pg):
    """Hide the dashboard's left menu (hamburger) for wide MLflow views."""
    try:
        pg.locator('header button[aria-label*="navigation" i], button#nav-toggle, header button').first.click(); pg.wait_for_timeout(800)
    except Exception as e: print('nav toggle', e)
