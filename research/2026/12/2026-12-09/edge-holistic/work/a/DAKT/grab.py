import sys,re,html
t=sys.stdin.read();t=re.sub(r'<style.*?</style>',' ',t,flags=re.S);t=re.sub(r'<[^>]+>',' ',t);t=html.unescape(t);t=re.sub(r'\s+',' ',t)
open(sys.argv[1],'w').write(t)
