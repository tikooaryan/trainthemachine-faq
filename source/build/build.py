import re, json, html
from playwright.sync_api import sync_playwright
src=open("/home/claude/faqpage/index.html").read()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(); pg.goto("file:///home/claude/faqpage/index.html"); pg.wait_for_timeout(800)
    faq=pg.evaluate("document.getElementById('faqlist').innerHTML")
    qa=pg.evaluate("[...document.querySelectorAll('.q')].map(d=>({q:d.querySelector('h3').childNodes[1].textContent,a:[...d.querySelectorAll('.ans p')].map(p=>p.textContent).join(' ')}))")
    b.close()
s=src
s=re.sub(r'<section class="band review" id="review">.*?</section>\n?','',s,flags=re.S)
s=s.replace('<a href="#review">For review</a>','')
s=re.sub(r'\s*<span class="draft">.*?</span>','',s)
s=s.replace("$('smap').innerHTML=","if($('smap'))$('smap').innerHTML=").replace("$('geo').innerHTML=","if($('geo'))$('geo').innerHTML=")
s=s.replace('<div class="faq" id="faqlist"></div>','<div class="faq" id="faqlist">'+faq+'</div>')
s=s.replace("$('faqlist').innerHTML=Q.map(","if(!$('faqlist').children.length)$('faqlist').innerHTML=Q.map(")
s=re.sub(r'<title>.*?</title>','<title>FAQ | Train the Machine: hands-on AI literacy for Classes 6–8</title>',s)
desc="Answers for parents, teachers and schools: how Train the Machine teaches Classes 6–8 how AI works by training real models in the browser, with no coding, mapped to CBSE and ICSE."
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":x["q"],"acceptedAnswer":{"@type":"Answer","text":x["a"]}} for x in qa]}
head=f'''<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="https://trainthemachine.com/faq/">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:title" content="Train the Machine FAQ">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="https://trainthemachine.com/faq/">
<meta property="og:image" content="https://trainthemachine.com/faq/media/textbooks.jpg">
<script type="application/ld+json">
{json.dumps(ld,ensure_ascii=False,indent=1)}
</script>'''
s=re.sub(r'<meta name="claude:search"[^>]*>',head,s)
open("/home/claude/site/faq/index.html","w").write(s)
print(len(qa),"questions in JSON-LD")
