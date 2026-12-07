import sys,re
from bs4 import BeautifulSoup
for f in sys.argv[1:]:
    s=open(f,errors='ignore').read()
    b=BeautifulSoup(s,'html.parser')
    for t in b(['script','style','noscript','svg']): t.decompose()
    t=re.sub(r'\n\s*\n+','\n',b.get_text('\n'))
    open(f.replace('.html','.txt'),'w').write(t)
    print(f,len(t))
