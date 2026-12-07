import re,html,sys
def txt(f):
    s=open(f,errors='ignore').read()
    s=re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>',' ',s,flags=re.S)
    s=re.sub(r'<[^>]+>','\n',s); s=html.unescape(s)
    s=re.sub(r'[ \t]+',' ',s); s=re.sub(r'\n\s*\n+','\n',s)
    return s
if __name__=='__main__':
    f=sys.argv[1]; t=txt(f).replace('\n','|')
    for pat in sys.argv[2:]:
        for m in list(re.finditer(pat,t,flags=re.I))[:3]:
            print('>>',pat,':',t[max(0,m.start()-300):m.start()+900]); print()
