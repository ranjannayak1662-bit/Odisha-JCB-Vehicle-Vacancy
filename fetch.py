import urllib.request, urllib.parse, xml.etree.ElementTree as ET, json, datetime, time
from email.utils import parsedate_to_datetime
queries=[("JCB rental Odisha","rental"),("excavator hire Odisha","rental"),("JCB hire contract Odisha","contract"),("JCB tender Odisha","contract"),("JCB operator vacancy Odisha","operator")]
found={}
errors=0
for q,cat in queries:
 try:
  url="https://news.google.com/rss/search?"+urllib.parse.urlencode({"q":q+" when:30d","hl":"en-IN","gl":"IN","ceid":"IN:en"})
  req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
  with urllib.request.urlopen(req,timeout=30) as r: root=ET.fromstring(r.read())
  for item in root.findall(".//item"):
   link=item.findtext("link","")
   title=item.findtext("title","")
   if link and title:
    found[link]={"title":title,"url":link,"source":item.findtext("source","Google News"),"date":item.findtext("pubDate",""),"category":cat}
  time.sleep(1)
 except Exception as e:
  errors+=1
  print(q,str(e))
if errors==len(queries): raise RuntimeError("All RSS searches failed; keeping previous results")
with open("leads.json","w",encoding="utf-8") as f:
 json.dump({"updated":datetime.datetime.now(datetime.timezone.utc).isoformat(),"leads":list(found.values()),"errors":errors},f,ensure_ascii=False,indent=2)
