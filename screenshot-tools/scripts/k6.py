import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
def nodes(pg):
    return pg.evaluate("""()=>{const o={};const all=[...document.querySelectorAll('[data-kind="node"]')].map(e=>{const r=e.getBoundingClientRect();
      return {e,t:e.getAttribute('data-type'),id:e.getAttribute('data-id'),txt:[...e.querySelectorAll('text')].map(x=>x.textContent.trim()).filter(Boolean),x:r.x,y:r.y,w:r.width,h:r.height}}).filter(n=>n.w>40);
      const inside=(a,b)=>{const cx=a.x+a.w/2,cy=a.y+a.h/2;return cx>b.x&&cx<b.x+b.w&&cy>b.y&&cy<b.y+b.h};
      for(const n of all){let k=null;
        if(n.t==='workload') k='w:'+n.txt.slice(-1)[0];
        else if(n.t==='part-of') k='part-of:'+n.id;
        else if(n.t==='helm-release'&&n.h>80){const hw=all.find(m=>m.t==='helm-workload'&&inside(m,n)); if(hw) k='helm-release:'+hw.txt.slice(-1)[0];}
        if(k&&(!o[k]||o[k].w*o[k].h<n.w*n.h)) o[k]={t:n.t,x:n.x,y:n.y,w:n.w,h:n.h};}
      return o}""")
def drag(pg,key,tx,ty):
  for _ in range(4):
    it=nodes(pg).get(key)
    if it:
        cx=it['x']+it['w']/2; cy=it['y']+it['h']/2 if it['t']!='workload' else it['y']+it['h']*0.35
        if abs(cx-tx)<12 and abs(cy-ty)<12: return
    _drag(pg,key,tx,ty)
def _drag(pg,key,tx,ty):
    it=nodes(pg).get(key)
    if not it: print('miss',key); return
    if it['t']=='helm-release': gx,gy=it['x']+14,it['y']+14; dx,dy=tx-(it['x']+it['w']/2),ty-(it['y']+it['h']/2)
    elif it['t']=='part-of': gx,gy=it['x']+it['w']/2,it['y']+12; dx,dy=tx-(it['x']+it['w']/2),ty-(it['y']+it['h']/2)
    else: gx,gy=it['x']+it['w']/2,it['y']+it['h']*0.35; dx,dy=tx-gx,ty-gy
    pg.mouse.move(gx,gy); pg.mouse.down(); pg.mouse.move(gx+dx/2,gy+dy/2,steps=8); pg.mouse.move(gx+dx,gy+dy,steps=8); pg.mouse.up(); pg.wait_for_timeout(600)
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    pg.get_by_role('button',name='Zoom Out').click(); pg.wait_for_timeout(800)
    g=nodes(pg)['helm-release:canopy-ui']; S=g['w']*1.15; print('S',S)
    drag(pg,'part-of:group:ogx',1350,760)
    ws=[k for k in nodes(pg) if k.startswith('w:') and 'dspa' in k and k not in ('w:ds-pipeline-dspa','w:mariadb-dspa')]
    print(ws)
    X=[520+i*S for i in range(6)]; A=330; B=A+S*1.25; C=B+S*1.15
    for k,x in zip(ws,X): drag(pg,k,x,C)
    for k,(x,y) in [('w:s4-cre…uckets',(X[1],B)),('w:ds-pipeline-dspa',(X[2],B)),('w:mariadb-dspa',(X[3],B)),('helm-release:s4',(X[0],B+20)),
                    ('w:user1-canopy',(X[3],A)),('w:genai-pgvector',(X[4],A)),('helm-release:canopy-ui',(X[0],A+20)),('helm-release:canopy-backend',(X[1]+10,A+20)),('part-of:group:ogx',(X[2]+25,A+30))]:
        drag(pg,k,x,y)
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500); pg.mouse.move(5,5); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/shots/sj/w-topo2.png'); b.close()
