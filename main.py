import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=re.compile(r'[^\W_]+')
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f,encoding='utf-8'))
  a,b,h,m=d['name'],d['mood'],d['history'],d['message']
  g={x.lower()for x in w(m)if len(x)>2}
  r=[];l=None
  for t in h:
   if t[0]=='c':l=t[11:]
   elif any(len(x)>2 and x.lower()in g for x in w(t[6:])):r+=n(t[6:])
  r=list(dict.fromkeys(r));v=M[b]
  s=a+', '+v+'! '+('i remember '+' and '.join(r)+'.'if r else'tell me more.')
  if l and[x.lower()for x in w(s)]==[x.lower()for x in w(l)]:s+=' again'
  if len(s)>400:s=a+', '+v+'! '+' '.join(r)+'.'
  e=[];c=''
  for x in n(m):
   y=(c+' '+x)if c else'mentioned '+x
   if len(y)>100:
    if c:e+=[c]
    c='mentioned '+x
    if len(c)>100:c=x
   else:c=y
  if c:e+=[c]
  o=open(O+'/'+f[:-3]+'.out','w',encoding='utf-8');json.dump({'reply':s,'remember':e},o,ensure_ascii=False);o.write('\n')
