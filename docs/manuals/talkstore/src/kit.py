"""매뉴얼 화면 부품 모음. 문구를 고칠 때는 pages.py만 수정하면 됩니다."""
MENU=['스토어전시','상품','라이브','판매관리','정산관리','고객혜택','마케팅메시지','통계','판매자정보']
def nav(on): return '<div class="nav"><span class="lg"><b>톡스토어</b> 판매자센터</span>'+''.join(f'<span class="{"on" if m==on else ""}">{m}</span>' for m in MENU)+'<span class="btn0">+ 상품등록</span></div>'
def pin(n): return f'<i class="pin">{n}</i>'
def IN(t='',w=None,c=''): return f'<span class="in {c}"'+(f' style="width:{w}px"' if w else '')+f'>{t}</span>'
def SEL(t,w=None,c=''): return IN(t,w,'sel '+c)
def BT(t,c=''): return f'<span class="bt {c}">{t}</span>'
def CK(t,on=True): return f'<span class="ck {"on" if on else ""}">{t}</span>'
def RA(t,on=False): return f'<span class="ra {"on" if on else ""}">{t}</span>'
def H(t,red=False): return f'<span class="h {"rd" if red else ""}">{t}</span>'
ON='<span class="tg"><b>on</b><span>off</span></span>'
def R(lb,ct,p=None,req=False,hl=False): return f'<div class="r {"hl" if hl else ""}">{pin(p) if p else ""}<div class="lb">{lb}{"<i>*</i>" if req else ""}</div><div class="ct">{ct}</div></div>'
def MT(t,right=''): return f'<div class="mt"><span>{t}</span>{right}</div>'
def MK(on,*rows): return f'<div class="mk">{nav(on)}<div class="mb">{"".join(rows)}</div></div>'
def ST(*it): return '<div class="st">'+''.join(f'<div class="s">{pin(n)}<div><h3>{h}</h3><p>{p}</p></div></div>' for n,h,p in it)+'</div>'
def NT(t,*li,y=False): return f'<div class="nt {"y" if y else ""}"><div class="t">{t}</div>'+(li[0] if len(li)==1 else '<ul>'+''.join(f'<li>{x}</li>' for x in li)+'</ul>')+'</div>'
def TB(head,rows,widths=None,hl=()):
    w=widths or ['']*len(head)
    return '<table class="tb"><tr>'+''.join(f'<th style="width:{a}">{h}</th>' for h,a in zip(head,w))+'</tr>'+''.join(f'<tr class="{"y" if i in hl else ""}">'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for i,r in enumerate(rows))+'</table>'
def two(l,r): return f'<div class="bd"><div class="L">{l}</div><div class="Rr">{r}</div></div>'
def wide(*x): return f'<div class="bd"><div class="wide">{"".join(x)}</div></div>'
