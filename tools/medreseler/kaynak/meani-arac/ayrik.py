import os,re
from playwright.sync_api import sync_playwright
import sys;sys.argv=['x','meani','a','ا','b'];os.chdir('/home/claude/el-mihrab')
src=open('tools/medreseler/pdf_serh.py').read()
src=src.replace("g.pdf(path=y","print('uzun öbek:',g.evaluate('''()=>{document.body.style.width='120mm';const r=[...document.querySelectorAll('.cift')].map(c=>[Math.round(c.getBoundingClientRect().height),c.closest('section').id,c.innerText.slice(0,40)]).filter(x=>x[0]>665);document.body.style.width='';return r}'''));0 and g.pdf(path=y").replace("print(y,os.path","0 and print(y,os.path")
exec(src)
