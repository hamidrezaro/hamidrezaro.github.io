"""Generate the public HTML directly in the GitHub Pages checkout, using Python 3.9+."""
from html import escape as esc
from pathlib import Path
import json
import re

from icons import icon

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
SITE = 'https://' + (ROOT / 'CNAME').read_text().strip()
me = json.loads((SOURCE / 'profile.json').read_text(encoding='utf-8'))
papers = json.loads((SOURCE / 'papers.json').read_text(encoding='utf-8'))
by_key = {p['key']: p for p in papers}
pages = []
nav = {'About': '/', 'Research': '/research/', 'Publications': '/publications/',
       'Awards': '/awards/', 'Service': '/service/', 'CV': '/cv/'}


def paper_path(p):
    return '/publication/' + p['slug'] + '/'


def save(path, title, content, active='', description='', meta=''):
    """Keep links relative so the checkout also works from a local file."""
    canonical = SITE + path
    prefix = '../' * len(Path(path.strip('/')).parts) if path != '/404.html' else '/'
    menu = []
    for name, link in nav.items():
        current = ' aria-current="page"' if name == active else ''
        menu.append(f'<a href="{link}"{current}>{name}</a>')
    page_title = f"{title} — {me['name']}" if title else me['name']
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(page_title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{me['name']}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:title" content="{esc(page_title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{SITE}/images/profile.jpg">
  {meta}
  <link rel="icon" href="/assets/hrr.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
  <script src="/assets/theme.js"></script>
  <link rel="stylesheet" href="/assets/site.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="wrap top">
    <a class="mark" href="/" aria-label="{me['name']} home">HRR</a>
    <button type="button" id="menu" aria-controls="navigation" aria-expanded="false" hidden>
      Menu {icon('chevron')}
    </button>
    <nav id="navigation" aria-label="Main">{''.join(menu)}</nav>
    <button type="button" id="theme" hidden role="switch" aria-checked="false" aria-label="Dark mode">
      {icon('moon')}{icon('sun')}
    </button>
  </header>
  <main id="main" class="wrap">
    {content}
  </main>
</body>
</html>
"""
    html = re.sub('((?:href|src)=")/', lambda m: m[1] + (prefix or './'), html)
    target = ROOT / path.strip('/')
    if path.endswith('/'):
        target = target / 'index.html'
        pages.append(canonical)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('\n'.join(line.rstrip() for line in html.splitlines()) + '\n', encoding='utf-8')


def heading(title):
    return f'<h1>{esc(title)}</h1>'


def socials():
    links = {'Email': 'mailto:' + me['email'], **me['profiles']}
    items = [f'<a href="{esc(url)}">{icon(label)}{label}</a>' for label, url in links.items()]
    return '<div class="socials">' + ''.join(items) + '</div>'


def tags(p):
    return '<ul class="tags" aria-label="Keywords">' + ''.join(f'<li>{esc(t)}</li>' for t in p['tags']) + '</ul>'


def paper_row(p, compact=False):
    level = 'h3' if compact else 'h2'
    venue = p['short'] if compact else p['venue']
    return f"""
    <article class="paper-row">
      <div class="thumb"><img src="/assets/figures/{p['key']}-small.webp" alt="{esc(p['figure'])}" loading="lazy"></div>
      <div class="paper-info">
        <div class="venue"><span>{esc(venue)}</span><span>{p['year']}</span></div>
        <{level}><a href="{paper_path(p)}">{esc(p['title'])}</a></{level}>
        {tags(p)}
      </div>
      {icon('right')}
    </article>"""


def home():
    return f"""
    <section class="intro" aria-label="Biography">
      <div class="bio">
        <h1>Seyed Hamid&nbsp;Reza<br>Roodabeh</h1>
        <p class="lead">I use machine learning and robotics engineering to make surgical robots smarter and safer. My goal is to help surgeons catch mistakes early, respond to technical failures and improve outcomes for patients.</p>
        <p>I’m a PhD researcher at the <a href="https://engineering.virginia.edu/">University of Virginia</a> in Electrical and Computer Engineering. I work with <a href="https://engineering.virginia.edu/faculty/homa-alemzadeh">Homa Alemzadeh</a> in the <a href="https://uva-dsa.github.io/">Dependable Systems and Analytics</a> group.</p>
        <p>I earned my BS in Electrical and Control Engineering at Amirkabir University of Technology, where I worked on robots for remote rehabilitation.</p>
        {socials()}
      </div>
      <figure class="portrait">
        <div class="frame"><img src="/images/profile.jpg" alt="{me['name']}" width="853" height="1280" fetchpriority="high"></div>
        <figcaption>{icon('pin')}Charlottesville, Virginia</figcaption>
      </figure>
    </section>
    <div class="section-heading">
      <h2>Selected publications</h2>
      <a class="text-link" href="/publications/">All publications {icon('right')}</a>
    </div>
    {''.join(paper_row(by_key[key], True) for key in ('recovery', 'ral', 'midas'))}"""


def authors(p):
    result = []
    for i, name in enumerate(p['authors']):
        author = f'<strong>{esc(name)}</strong>' if name.endswith(' Roodabeh') else esc(name)
        result.append(author + ('<sup>*</sup>' if i < p.get('equal', 0) else ''))
    return ', '.join(result)


def resources(p):
    links = [f'<a class="button primary" href="/files/{p["pdf"]}" download>{icon("download")}Download PDF</a>']
    for label, url in p['links'].items():
        links.append(f'<a class="button" href="{esc(url)}">{esc(label)}{icon("external")}</a>')
    return '<div class="resources">' + ''.join(links) + '</div>'


def paper_page(p):
    meta = {'title': [p['title']], 'author': p['authors'], 'publication_date': [p['year']],
            'pdf_url': [SITE + '/files/' + p['pdf']]}
    meta['conference_title' if p['key'].startswith('icra') or p['key'] == 'parsian' else 'journal_title'] = [p['venue']]
    doi = ''
    if 'doi' in p:
        meta['doi'] = [p['doi']]
        doi = f'<a href="https://doi.org/{p["doi"]}">doi.org/{p["doi"]}</a>'
    metadata = '\n  '.join(f'<meta name="citation_{k}" content="{esc(str(v))}">' for k, values in meta.items() for v in values)
    abstract = ''.join(f'<p>{esc(para)}</p>' for para in p['abstract'].splitlines())
    equal = '<small>* Equal contribution</small>' if p.get('equal') else ''
    content = f"""
    <article class="detail">
      <a href="/publications/" class="back">{icon('left')} All publications</a>
      <h1>{esc(p['title'])}</h1>
      <p class="authors">{authors(p)}</p>
      {equal}
      <p class="citation">Published in <strong>{esc(p['venue'])}</strong> · {p['year']} · {esc(p['citation'])}</p>
      {doi}
      {resources(p)}
      <figure class="full-figure">
        <a href="/assets/figures/{p['key']}.webp" aria-label="Open full-size figure">
          <img src="/assets/figures/{p['key']}.webp" alt="{esc(p['figure'])}">
        </a>
        <figcaption>{esc(p['figure'])}</figcaption>
      </figure>
      <section class="abstract">
        <h2>Abstract</h2>
        {abstract}
        {tags(p)}
      </section>
    </article>"""
    save(paper_path(p), p['title'], content, 'Publications', p['figure'], metadata)


def research():
    themes = [
        ('Telesurgery error identification and mitigation',
         'How should a surgical robot respond when a system fails or a surgeon makes a mistake? I built NetFI to study how lost or delayed commands affect individual movements in a telesurgery simulator. My recovery controller predicts missing commands during brief interruptions. For longer outages, it uses the current surgical gesture to finish the subtask.',
         ['recovery', 'icra2026']),
        ('Activity and error understanding',
         'I combine video, robot motion and descriptions of each step to predict what comes next and detect errors as they happen.',
         ['ral', 'icra2024']),
        ('Collecting data across surgical robots',
         'Researchers often can’t access the motion data inside a surgical robot. We built MiDAS to collect synchronized surgical video, hand motion data and pedal signals using external sensors. We tested it on the Raven-II and da Vinci Xi and released the resulting datasets.',
         ['midas'])
    ]
    sections = []
    for title, text, keys in themes:
        links = ''.join(f'<li><a href="{paper_path(by_key[k])}">{esc(by_key[k]["title"])} {icon("right")}</a></li>' for k in keys)
        sections.append(f"""
        <section class="topic">
          <div><h2>{title}</h2><p>{text}</p><ul>{links}</ul></div>
          <a href="{paper_path(by_key[keys[0]])}" class="topic-image"><img src="/assets/figures/{keys[0]}.webp" alt="{esc(by_key[keys[0]]['figure'])}"></a>
        </section>""")
    return '<div class="page-heading">' + heading('Research') + '</div>' + ''.join(sections)


def awards():
    entries = ''.join(f"""
    <section class="cv-row">
      <h2>{esc(item['term'])}</h2>
      <div><h3>{esc(item['name'])}</h3><p>{esc(item['institution'])}</p></div>
    </section>""" for item in me['awards'])
    return '<div class="page-heading">' + heading('Awards') + '</div>' + entries


def service():
    venues = ''.join(f'<div><dt>{esc(item["short"])}</dt><dd>{esc(item["name"])}</dd></div>'
                     for item in me['reviewing'])
    return f"""
    <div class="page-heading">{heading('Service')}</div>
    <section class="cv-row">
      <h2>Reviewer</h2>
      <dl class="venues">{venues}</dl>
    </section>"""


def cv():
    def entry(kind, title, subtitle, dates, summary=None):
        detail = f'<p class="subtle">{esc(summary)}</p>' if summary else ''
        return f"""
      <div class="{kind}">
        <div class="dated"><h3>{esc(title)}</h3><span>{esc(dates)}</span></div>
        <p>{esc(subtitle)}</p>{detail}
      </div>"""

    education = ''.join(entry('degree', edu['school'], edu['degree'], edu['dates'], edu.get('note'))
                        for edu in me['education'])
    work = ''.join(entry('job', job['role'], job['organization'], job['dates'], job['summary'])
                   for job in me['work'])
    highlights = ''.join(f'<li><a href="{paper_path(by_key[item["paper"]])}">{item["title"]}</a> {item["text"]}</li>' for item in me['experience'])
    teaching = me['teaching']
    courses = ''.join(f'<li class="dated">{esc(c["name"])}<span>{esc(c["term"])}</span></li>'
                      for c in teaching['courses'])
    skills = ''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key, value in me['skills'].items())
    selected = ''.join(f"""<li>
      <h3><a href="{paper_path(p)}">{esc(p['title'])}</a></h3>
      <div>{authors(p)}</div><div class="subtle">{p['venue']} · {p['year']}</div>
    </li>""" for p in papers if p['year'] >= 2024)
    return f"""
    <div class="page-heading">
      {heading('Curriculum vitae')}
      <a class="button primary" href="/files/cv.pdf" download="Hamid-Roodabeh-CV.pdf">{icon('download')} Download CV</a>
    </div>
    <div class="cv-contact"><strong>{me['name']}</strong> <span>{me['location']}</span> <a href="mailto:{me['email']}">{me['email']}</a></div>
    <section class="cv-row"><h2>Education</h2><div>{education}</div></section>
    <section class="cv-row">
      <h2>Research experience</h2>
      <div>
        <div class="dated"><h3>{me['role']}</h3><span>{me['education'][0]['dates']}</span></div>
        <p>University of Virginia · {me['location']}</p>
        <ul class="highlights">{highlights}</ul>
      </div>
    </section>
    <section class="cv-row" id="teaching">
      <h2>Teaching</h2>
      <div>
        <div class="dated"><h3>{esc(teaching['role'])}</h3><span>{esc(teaching['dates'])}</span></div>
        <p>{esc(teaching['institution'])} · {esc(teaching['location'])}</p>
        <ul class="courses">{courses}</ul>
        <p>{esc(teaching['summary'])}</p>
      </div>
    </section>
    <section class="cv-row"><h2>Technical skills</h2><dl>{skills}</dl></section>
    <section class="cv-row"><h2>Selected publications</h2><div>
      <ol class="cv-papers">{selected}</ol>
      <small>* Equal contribution</small>
    </div></section>
    <section class="cv-row" id="work-experience"><h2>Work experience</h2><div>{work}</div></section>
    {socials()}"""


def main():
    save('/', '', home(), 'About', 'I use machine learning and robotics engineering to help surgeons catch mistakes early and respond to technical failures.')
    save('/research/', 'Research', research(), 'Research', 'Research on how surgical robots can recognize human errors, respond to technical failures and collect synchronized data.')
    save('/publications/', 'Publications', f"""
    <div class="page-heading">
      {heading('Publications')}
      <a class="text-link" href="{esc(me['profiles']['Google Scholar'])}">Google Scholar {icon('external')}</a>
    </div>
    {''.join(paper_row(p) for p in papers)}""", 'Publications', 'Papers, code, project pages and datasets for surgical robotics and multimodal machine learning.')
    for p in papers:
        paper_page(p)
    save('/awards/', 'Awards', awards(), 'Awards', 'Awards and fellowships of ' + me['name'] + '.')
    save('/service/', 'Service', service(), 'Service', 'Reviewer for IEEE Robotics and Automation Letters, ICRA, and the Journal of Machine Learning for Modeling and Computing.')
    save('/cv/', 'Curriculum vitae', cv(), 'CV', 'Education, research, teaching, technical skills, selected publications and work experience of ' + me['name'] + '.')
    save('/404.html', 'Page not found', f'<div class="page-heading">{heading("Page not found")}</div><a class="text-link" href="/">{icon("left")} Return home</a>')
    for old, url in [('about/', '/'), ('about.html', '/'), ('resume/', '/cv/')]:
        path = ROOT / old
        if old.endswith('/'):
            path = path / 'index.html'
        path.parent.mkdir(exist_ok=True)
        target = ('../' if old.endswith('/') else './') + url.lstrip('/')
        path.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{me["name"]}</title><link rel="canonical" href="{SITE}{url}"><meta http-equiv="refresh" content="0;url={target}"><a href="{target}">Continue</a></html>\n', encoding='utf-8')
    urls = ''.join(f'  <url><loc>{url}</loc></url>\n' for url in pages)
    (ROOT / 'sitemap.xml').write_text(f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding='utf-8')


if __name__ == '__main__':
    main()
