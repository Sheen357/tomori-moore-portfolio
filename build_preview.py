"""Generate a portable, offline preview from the project templates."""
from app import app, PROJECTS, NOTES, SKILLS
from pathlib import Path
from flask import render_template
import html, base64
e=html.escape
root=Path(__file__).parent
with app.test_client() as c:
    s=c.get('/').get_data(as_text=True)
    css=(root/'static/style.css').read_text(encoding='utf-8')+'\n.preview-details{display:none}.preview-details:has(article:target){display:block}.preview-details article{display:none}.preview-details article:target{display:block}'
    s=s.replace('<link rel="stylesheet" href="/static/lab.css">','<style>'+(root/'static/lab.css').read_text(encoding='utf-8')+'</style>')
    s=s.replace('<script src="/static/lab.js" defer></script>','<script>'+(root/'static/lab.js').read_text(encoding='utf-8')+'</script>')
    icons=base64.b64encode((root/'static/tools.woff').read_bytes()).decode()
    license_text=(root/'static/devicon-LICENSE.txt').read_text(encoding='utf-8')
    css=css.replace('url("tools.woff")','url("data:font/woff;base64,'+icons+'")')
    s=s.replace('<link rel="stylesheet" href="/static/style.css">','<style>/* Devicon\n'+license_text+'*/\n'+css+'</style>')
    s=s.replace('<script src="/static/site.js" defer></script>','<script>'+ (root/'static/site.js').read_text(encoding='utf-8') +'</script>')
    s=s.replace('/static/hero.png','data:image/png;base64,'+base64.b64encode((root/'static/hero.png').read_bytes()).decode())
    s=s.replace('href="/"','href="#main"').replace('href="/#','href="#')
    details='<section class="container section preview-details" aria-label="Project and journal details"><div class="section-head"><h2>Explore the work<span>.</span></h2></div>'
    for slug,p in PROJECTS.items():
        s=s.replace('/projects/'+slug+'/', '#project-'+slug)
        demo=render_template('_project_preview.html', project=p) if p.get('preview') else ''
        details+=f'<article id="project-{slug}"><a class="back" href="#projects">All projects</a><p class="eyebrow">{e(p["category"])} / {e(p["state"])}</p><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p>{demo}<button type="button" class="gallery-opener" data-gallery="{slug}" aria-haspopup="dialog">View gallery</button><h4>Problem & purpose</h4><p>{e(p["problem"])}</p><h4>Implementation</h4><ul>'+''.join('<li>'+e(t)+'</li>' for t in p['implementation'])+f'</ul><h4>Outcome</h4><p>{e(p["outcome"])}</p><h4>Next steps</h4><p>{e(p["next"])}</p></article>'
    for slug,n in NOTES.items():
        s=s.replace('/journal/'+slug+'/', '#note-'+slug)
        details+=f'<article id="note-{slug}"><a class="back" href="#journal">Journal</a><p class="eyebrow">{e(n["topic"])}</p><h3>{e(n["title"])}</h3><p>{e(n["intro"])}</p><h4>Takeaways</h4><ul>'+''.join('<li>'+e(t)+'</li>' for t in n['points'])+f'</ul><a class="primary" href="#project-{n["project"]}">Related project</a></article>'
    for slug,k in SKILLS.items():
        s=s.replace('/skills/'+slug+'/', '#skill-'+slug)
        details+=f'<article id="skill-{slug}"><a class="back" href="#toolkit">Skills</a><h3>{e(k["title"])}</h3><ul>'+''.join('<li>'+e(t)+'</li>' for t in k["topics"])+f'</ul><a class="primary" href="#project-{k["project"]}">Related project</a></article>'
    s=s.replace('</main>',details+'</section></main>')
    banner=base64.b64encode((root/'static/mori-banner.webp').read_bytes()).decode()
    s=s.replace('/static/mori-banner.webp', 'data:image/webp;base64,'+banner)
    s=s.replace('src="/static/', 'src="../static/')
    # Open the full gaming preview from the extracted project without a server.
    for p in PROJECTS.values():
        if p.get('preview'):
            s=s.replace('href="/static/'+p['preview']+'"', 'href="../static/'+p['preview']+'"')
    assert 'id="project-operations-stack"' in s and 'id="note-monitoring"' in s
    preview=root/'preview'
    preview.mkdir(exist_ok=True)
    (preview/'index.html').write_text(s, encoding='utf-8')
