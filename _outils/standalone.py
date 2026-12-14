import re,base64,os,sys,mimetypes
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
def uri(path):
    m=mimetypes.guess_type(path)[0] or ('font/woff2' if path.endswith('woff2') else 'application/octet-stream')
    return f"data:{m};base64,"+base64.b64encode(open(path,'rb').read()).decode()
css=open(f'{src}/assets/css/site.css').read()
css=re.sub(r"url\((['\"]?)\.\./fonts/([^'\")]+)\1\)",lambda m:f"url({uri(src+'/assets/fonts/'+m.group(2))})",css)
def small(n):
    b,e=os.path.splitext(n); v=f'{src}/assets/img/{b}-800{e}'
    return v if os.path.exists(v) else f'{src}/assets/img/{n}'
img=lambda t:re.sub(r"(?<![/\w])assets/img/([\w.\-]+)",lambda m:uri(small(m.group(1))),t)
css=re.sub(r"url\((['\"]?)\.\./img/([^'\")]+)\1\)",lambda m:f"url({uri(src+'/assets/img/'+m.group(2))})",css)
js={n:img(open(f'{src}/assets/js/{n}').read()) for n in os.listdir(f'{src}/assets/js')}
for f in sorted(os.listdir(src)):
    if not f.endswith('.html'): continue
    h=open(f'{src}/{f}').read()
    h=re.sub(r'<link[^>]+rel="preload"[^>]+>','',h)
    h=re.sub(r'<link[^>]+href="assets/css/site\.css(?:\?v=\w+)?"[^>]*>',lambda m:'<style>'+css+'</style>',h)
    h=re.sub(r'<script[^>]+src="assets/js/([\w.\-]+)(?:\?v=\w+)?"[^>]*></script>',lambda m:'<script>'+js[m.group(1)].replace('</script','<\\/script')+'</script>',h)
    h=re.sub(r' srcset="[^"]*" sizes="[^"]*"','',h)
    h=img(h); open(f'{dst}/{f}','w').write(h)
print('ok')
