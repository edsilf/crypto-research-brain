import sys,re,json
f,out=sys.argv[1],sys.argv[2]
t=open(f).read().replace("\x00","")
i=t.find('"markdown": "')
if i<0: i=t.find('"markdown":"'); 
j=t.find('"metadata"',i)
seg=t[t.find('"',t.find(':',i)+1)+1:j].rstrip().rstrip(',').rstrip().rstrip('"')
try: seg=json.loads('"'+seg+'"')
except Exception: seg=seg.replace('\\n','\n')
open(out,'w').write(seg); print(out,len(seg))
