s=open('/workspace/bz-menu-rituali/mega/preview-desktop.html').read()
js=open('/workspace/bz-menu-rituali/mega-v2/bz-menu-mega.js').read()
css=open('/workspace/bz-menu-rituali/mega-v2/bz-menu-mega.css').read()
lens='<svg viewBox="0 0 256 256" aria-hidden="true" focusable="false" fill="currentColor"><path d="M229.66,218.34l-50.07-50.06a88.11,88.11,0,1,0-11.31,11.31l50.06,50.07a8,8,0,0,0,11.32-11.32ZM40,112a72,72,0,1,1,72,72A72.08,72.08,0,0,1,40,112Z"></path></svg>'
ph=['Cerca tra pietre, gioielli, incensi…','Cerca tra creme, saponi, oli…']
i=s.find('<nav class="main-nav'); j=s.find('</nav>',i)
nav=s[i:j]
parts=nav.split('<ul class="bz-menu-sub"><li class="bz-menu-vedi">')
assert len(parts)==3
out=parts[0]
for k in (0,1):
    form='<ul class="bz-menu-sub"><li class="bz-menu-search"><form action="/search" method="get" role="search"><label><span class="bz-vh">Cerca nel negozio</span>'+lens+'<input type="search" name="q" placeholder="'+ph[k]+'" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="search"></label></form></li><li class="bz-menu-vedi">'
    out+=form+parts[k+1]
s=s[:i]+out+s[j:]
k=s.rfind('</body>')
s=s[:k]+'<style id="bz-mega-v2">'+css+'</style><script id="bz-mega-v2-js">'+js+'</'+'script>'+s[k:]
open('/workspace/bz-menu-rituali/mega-v2/mega.html','w').write(s)
print('ok',len(s))
