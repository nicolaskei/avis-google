import re,json,pathlib
out=pathlib.Path('/tmp/gh')
def conv(src,name,rootid=None):
    s=pathlib.Path(src).read_text(encoding='utf-8')
    scripts=re.findall(r'<script>(.*?)</script>',s,re.S)
    markup=re.sub(r'<script>.*?</script>','',s,flags=re.S)
    guard="if(document.getElementById('%s'))return;"%name
    root=("var r=document.getElementById('li40-avis-car-root');if(!r)return;r.insertAdjacentHTML('beforebegin',H);" if rootid else "document.body.insertAdjacentHTML('beforeend',H);")
    js="(function(){"+guard+"var H="+json.dumps(markup,ensure_ascii=False)+";"+root+"\n"+"\n".join(scripts)+"\n})();\n"
    return js
b=conv('/mnt/user-data/outputs/avis-google-badge-landes-immo-40.html','li40-avis-badge')
c=conv('/mnt/user-data/outputs/avis-google-carrousel-estimateur-landes-immo-40.html','li40-avis-car',True)
(out/'badge.js').write_text(b,encoding='utf-8'); (out/'carrousel.js').write_text(c,encoding='utf-8')
print(len(b),len(c))
