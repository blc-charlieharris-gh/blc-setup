import json,os,sys,base64,urllib.request,pathlib
K=[l for l in pathlib.Path(os.path.expanduser('~/code/BLC/.env.local')).read_text().splitlines() if l.startswith('OPENROUTER')][0].split('=',1)[1].strip().strip('"').replace('\\n','')
prompt,out=sys.argv[1],sys.argv[2]
body={"model":"google/lyria-3-pro-preview","messages":[{"role":"user","content":prompt}],"modalities":["text","audio"],"audio":{"format":"mp3"},"stream":True}
r=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",json.dumps(body).encode(),{"Authorization":"Bearer "+K,"Content-Type":"application/json"})
chunks=[];text='';fmt=None;first=None
for raw in urllib.request.urlopen(r,timeout=900):
    line=raw.decode().strip()
    if not line.startswith('data:'): continue
    p=line[5:].strip()
    if p=='[DONE]': break
    j=json.loads(p)
    if first is None: first=p[:300]
    for c in j.get('choices',[]):
        dl=c.get('delta',{})
        a=dl.get('audio')
        if a and a.get('data'): chunks.append(a['data'])
        if a and a.get('format'): fmt=a['format']
        if dl.get('content'): text+=dl['content']
data=b''.join(base64.b64decode(c) for c in chunks)
if not data: print('no audio',first,text[:500]); sys.exit(1)
open(out,'wb').write(data); print('saved',out,len(data),fmt,text[:200])
