import sys,re
for f in sys.argv[1:]:
    t=open(f).read()
    t=t.replace("\x00","");t=t.split('Structured content')[0]
    print("=== ",f.split('/')[-1])
    for m in re.finditer(r'"url":"(.*?)","title":"(.*?)","description":"(.*?)","position"',t,re.S):
        u,ti,d=m.groups()
        d=d.replace('\\n',' ')
        print("-",u,"|",ti[:90]);print("   ",re.sub(r'\s+',' ',d)[:650])
