import json,sys,re
nb=json.load(open(sys.argv[1])); out=["import subprocess,sys,os","os.environ.setdefault('MPLBACKEND','Agg')","async def __main():"]
body=[]
for c in nb['cells']:
    if c['cell_type']!='code': continue
    src=''.join(c['source']).replace('<USER_NAME>','user1').replace('<CLUSTER_DOMAIN>','apps.ocp.sjwz6.sandbox5492.opentlc.com')
    if src.startswith('%%bash'):
        body.append("print('#### CELL', flush=True)"); body.append('subprocess.run(["bash","-c",%r],check=True)'%src.split('\n',1)[1]); continue
    lines=[]
    for l in src.split('\n'):
        s=l.strip()
        m=re.match(r'^(\s*)[%!]pip install (.*)$',l)
        if m: lines.append(f"{m.group(1)}subprocess.run([sys.executable,'-m','pip','install','-q']+{m.group(2).split()!r},check=False)"); continue
        m2=re.match(r'^(\s*)%env (\w+)=(.*)$',l)
        if m2: lines.append(f"{m2.group(1)}os.environ[{m2.group(2)!r}]={m2.group(3)!r}"); continue
        if s.startswith('%') or s.startswith('!'): lines.append(re.match(r'^\s*',l).group(0)+'pass # '+s); continue
        if s=='display' or s.startswith('display('): lines.append(l.replace('display(','print(')); continue
        lines.append(l)
    body.append("print('#### CELL', flush=True)"); body+=lines
out+=['    '+l for l in body]
out+=["    globals().update(locals())","import asyncio; asyncio.run(__main())"]
open(sys.argv[2],'w').write('\n'.join(out))
