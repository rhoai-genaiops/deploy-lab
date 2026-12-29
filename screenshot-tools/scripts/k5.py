import sys; sys.path.insert(0,'/tmp/shots/sj'); from lib import *
with sync_playwright() as p:
    b,c,pg=start(p); topo_ready(pg,'user1-canopy',pan=None)
    topo_arrange(pg,[('group:ogx',(1300,640))])
    it=topo_items(pg); print(list(it)); dsp=[k.split(':',1)[1] for k in it if k.startswith('workload:') and 'dspa' in k and k!='workload:ds-pipeline-dspa']
    A=300;B=500;C=680; X=[480,650,820,990,1160,1330]
    t=[('helm-release:canopy-ui',(X[0],A)),('helm-release:canopy-backend',(X[1],A)),('group:ogx',(X[2],A+15)),('workload:user1-canopy',(X[3],A-20)),('workload:genai-pgvector',(X[4],A-20)),
       ('helm-release:s4',(X[0],B)),('workload:s4-cre',(X[1],B-20)),('workload:ds-pipeline-dspa',(X[2],B-20))]
    pos=[(X[3],B-20),(X[4],B-20),(X[0],C),(X[1],C),(X[2],C),(X[3],C),(X[4],C)]
    for n,pp in zip(dsp,pos): t.append(('workload:'+n,pp))
    # move far ones out of the way first to avoid overlaps: do it twice
    t=t[8:]+t[:8]
    topo_arrange(pg,t); topo_arrange(pg,t)
    print(list(topo_items(pg)))
    pg.get_by_role('button',name='Fit to Screen').click(); pg.wait_for_timeout(1500); pg.mouse.move(5,5); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/shots/sj/w-topo1.png'); b.close()
