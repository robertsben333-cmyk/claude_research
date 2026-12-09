import re,glob
for f in sorted(glob.glob('dl/er_*.txt')):
  t=open(f).read()
  b=re.search(r'[Bb]acklog[^.]{0,200}?\$\s?([\d.,]+) million',t)
  s=re.search(r'[Ss]ales (?:of|were|increased to|decreased to|rose to|totaled) \$\s?([\d.,]+) million',t)
  print(f, 'backlog', b.group(1) if b else None, 'sales', s.group(1) if s else None)
