"""실행: python3 build.py  →  ../manual.html 생성 후 render.js로 PNG/PDF 출력"""
import json
from pages import P
CH=[('시작 준비','1~4'),('상품등록','5~9'),('옵션·추가상품','10~14'),('상세·배송·전시','15~20'),('톡딜','21~30'),('판매 운영','31~40')]
def cover():
    toc=''.join(f'<div style="display:flex;justify-content:space-between;border-top:2px solid #1b1d23;padding:13px 2px;font-size:22px;font-weight:700"><span>{a}</span><span>{b}쪽</span></div>' for a,b in CH)
    return f'''<section class="pg cv" data-name="표지"><div style="position:absolute;inset:80px 90px;display:flex;flex-direction:column;justify-content:space-between"><div><p style="font-size:26px;font-weight:700">카카오톡스토어 판매자센터</p><h1 style="font-size:92px;line-height:1.12;font-weight:900;letter-spacing:-3.5px;margin-top:16px">상품등록부터<br>톡딜까지, 메뉴별<br>운영 매뉴얼</h1></div><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:120px"><div style="font-size:21px;line-height:1.6;font-weight:600;flex:none"><b style="font-size:34px;font-weight:900">노노스</b><br>2026년 12월 확인 기준</div><div style="flex:1;display:grid;grid-template-columns:1fr 1fr;gap:0 44px">{toc}</div></div></div></section>'''
out=[cover()]
for i,(n,path,t,star,body) in enumerate(P,1):
    out.append(f'<section class="pg" data-name="{n}"><div class="hd"><div><div class="path">{path}</div><h1>{t}</h1></div>{f"<span class=star>{star}</span>" if star else ""}</div>{body}<div class="ft"><span><b>노노스</b> 카카오톡스토어 운영 매뉴얼 · 화면은 설명용으로 다시 그린 예시입니다</span><span><b>{i}</b> / {len(P)}</span></div></section>')
open('manual.html','w',encoding='utf8').write('<!doctype html><html lang="ko"><meta charset="utf-8"><title>카카오톡스토어 운영 매뉴얼 | 노노스</title><link rel="stylesheet" href="style.css"><body>'+''.join(out)+'''<script>/* 표 위주 쪽은 빈 공간만큼 글자를 키움 */
document.fonts.ready.then(()=>{document.querySelectorAll('.wide').forEach(w=>{const lim=w.parentElement.getBoundingClientRect().bottom+1;
for(let z=1.34;z>=1;z-=.02){w.style.zoom=z;const over=[...w.querySelectorAll('*')].some(e=>e.getBoundingClientRect().bottom>lim)||[...w.querySelectorAll('.mk,.mb,.cd')].some(e=>e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1);if(!over)break}});window.fit=1})</script></body></html>''')
print(len(P)); print([(i,p[0]) for i,p in enumerate(P,1)])
