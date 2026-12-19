from build import root
import json,html
q=json.loads((root/'prompts.json').read_text())
keys=json.loads((root/'keys.json').read_text())
page="""<!doctype html><html lang="vi"><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Giỗ Đầu 12 · Khó + Chat</title>
<style>body{max-width:1200px;margin:4vw auto;padding:0 4vw;background:#171612;color:#ede7d9;font:17px/1.6 system-ui}h1{font:clamp(40px,7vw,86px) Georgia;margin:0}summary,h2{color:#ebc77c;cursor:pointer}details{border-top:1px solid #60513b;padding:14px 0}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,345px),1fr));gap:3vw}article{white-space:pre-wrap}code{font-size:18px}</style><h1>Giỗ Đầu 12 · Khó + Chat</h1><p>12 tình huống · 36 đề bài · 6 câu hỏi mỗi đề</p>"""
titles=['Ba thế hệ','Bốn đời','Tháng Mười Một nhuần','Lịch trực của Hằng','Sao kê quỹ giỗ','Bao lì xì','Thứ tự thắp hương','Lọ hoa trên bàn thờ','Ai đi ăn giỗ?','Ba anh em góp tiền','Cách xưng hô','Tin nhắn mất tên']
for title,s,r,t in zip(titles,q[::3],q[1::3],q[2::3],strict=True):
 k=s['id'][1:]
 page+=f'<details><summary>{k} · {title} · {r["region"]}</summary><section>'
 for label,x in [('Tin nhắn',t),('Phổ thông',s),(r['region'],r)]:
  page+=f'<article><h2>{label}</h2>{html.escape(x["prompt"])}</article>'
 page+=f'</section><details><summary>Xem đáp án</summary><code>{keys[k]}</code></details></details>'
(root/'index.html').write_text(page+'</html>')
