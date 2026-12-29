import json,urllib.request
r=urllib.request.Request("http://canopy-backend.user1-test.svc.cluster.local:8000/socratic-tutor",json.dumps({"prompt":"What is 12 times 7?"}).encode(),{"Content-Type":"application/json"})
try:
    out=urllib.request.urlopen(r,timeout=240).read().decode()
    txt=''.join(json.loads(l[6:]).get('delta','') for l in out.splitlines() if l.startswith('data: {'))
    print(txt[:500] or out[:500])
except Exception as e: print("ERR",e,getattr(e,'read',lambda:b'')()[:300])
