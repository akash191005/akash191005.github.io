from pathlib import Path
from docx import Document
import html,json,re
root=Path(__file__).resolve().parents[1]
blog=root/'blog'
posts=[]
for folder in blog.iterdir():
 if not folder.is_dir() or not re.fullmatch(r'Blog-(\d+)',folder.name,re.I): continue
 docs=sorted(folder.glob('*.docx'))
 if not docs: continue
 doc=docs[0]
 paragraphs=[]
 for p in Document(doc).paragraphs:
  text=p.text.strip()
  if not text: continue
  tag='p'
  if p.style and p.style.name.startswith('Heading'):
   try: tag='h'+str(min(3,max(2,int(p.style.name.split()[-1])+1)))
   except (ValueError,IndexError): tag='h2'
  paragraphs.append(f'<{tag}>{html.escape(text)}</{tag}>')
 cover=''
 for ext in ('jpg','jpeg','png','webp'):
  candidate=folder/'pics'/('cover.'+ext)
  if candidate.exists(): cover=candidate.relative_to(root).as_posix();break
 if not cover:
  images=sorted(x for x in (folder/'pics').iterdir() if x.suffix.lower() in ('.jpg','.jpeg','.png','.webp'))
  if images:cover=images[0].relative_to(root).as_posix()
 number=int(re.search(r'\d+',folder.name).group())
 title=doc.stem.replace('_',' ').replace('-',' ')
 excerpt=' '.join(p.text.strip() for p in Document(doc).paragraphs if p.text.strip())[:170]
 posts.append(dict(slug=folder.name,title=title,cover=cover,html='\n'.join(paragraphs),excerpt=excerpt,order=number))
posts.sort(key=lambda p:p['order'],reverse=True)
(blog/'posts.json').write_text(json.dumps(posts,ensure_ascii=False,indent=2),encoding='utf-8')
print('Published',len(posts),'blog posts')
