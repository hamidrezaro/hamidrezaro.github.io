"""Write a single-page, text-based CV from the same records as the website.
Requires ReportLab. No old PDF, annotations, or redaction overlays are used.
"""
from html import escape
from io import BytesIO
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from build import SITE, ROOT, papers, me

INK = '#21211f'
ACCENT = '#a73517'
MUTED = '#504e48'
WIDTH, HEIGHT = letter
LEFT = 36
RIGHT = WIDTH - LEFT


def make_cv():
    buffer = BytesIO()
    c = Canvas(buffer, pagesize=letter, invariant=1)
    c.setAuthor(me['name'])
    c.setTitle(me['name'] + ' | Curriculum vitae')
    y = HEIGHT - 25

    def line(text, size=10, color=INK, font='Helvetica', right=None):
        nonlocal y
        c.setFillColor(HexColor(color))
        c.setFont(font, size)
        c.drawString(LEFT, y - size, text)
        if right:
            c.setFont('Helvetica', 9.5)
            c.drawRightString(RIGHT, y - size, right)
        y -= size + 3

    def paragraph(text, size=9.8, leading=12, gap=3, color=INK, indent=0):
        nonlocal y
        style = ParagraphStyle('body', fontName='Helvetica', textColor=HexColor(color),
                               fontSize=size, leading=leading, splitLongWords=False)
        p = Paragraph(text, style)
        _, h = p.wrap(RIGHT - LEFT - indent, HEIGHT)
        p.drawOn(c, LEFT + indent, y - h)
        y -= h + gap

    def section(label, note=None):
        nonlocal y
        y -= 7
        line(label, 12.5, ACCENT, 'Helvetica-Bold', note)
        c.setStrokeColor(HexColor('#d5cec2'))
        c.setLineWidth(.65)
        c.line(LEFT, y - 2, RIGHT, y - 2)
        y -= 8

    def link(label, url):
        return f'<link color="{ACCENT}" href="{escape(url)}">{escape(label)}</link>'

    line(me['name'], 24, INK, 'Helvetica-Bold')
    y -= 3
    contacts = [me['location'], link(me['email'], 'mailto:' + me['email']), link(SITE.split('//')[1], SITE)]
    contacts.extend(link(k, url) for k, url in me['profiles'].items())
    paragraph(' &nbsp; | &nbsp; '.join(contacts), size=9.6, color=MUTED)

    section('Education')
    for degree in me['education']:
        line(degree['school'], 10.5, INK, 'Helvetica-Bold', degree['dates'])
        paragraph(degree['degree'], gap=0)
        paragraph(degree['note'], size=9.5, color=MUTED, gap=3)

    section('Research experience')
    line(me['role'] + '  /  University of Virginia, ' + me['location'], 10.5, INK, 'Helvetica-Bold', me['education'][0]['dates'])
    y -= 2
    for entry in me['experience']:
        c.setFillColor(HexColor(ACCENT))
        c.circle(LEFT + 3, y - 6, 1.5, fill=1, stroke=0)
        paragraph(escape(entry['text']), gap=3, indent=12)

    section('Teaching')
    teaching = me['teaching']
    line(f"{teaching['role']}  /  {teaching['institution']}, {teaching['location']}",
         10.5, INK, 'Helvetica-Bold', teaching['dates'])
    terms_by_course = {}
    for course in teaching['courses']:
        terms_by_course.setdefault(course['name'], []).append(course['term'])
    for course, terms in terms_by_course.items():
        line(course, 9.7, INK, right=', '.join(terms))
    paragraph(escape(teaching['summary']), size=9.5, color=MUTED)

    section('Technical skills')
    for label, items in me['skills'].items():
        paragraph('<b>' + label + '</b> &nbsp; ' + escape(items), size=9.7, leading=12.1, gap=3)

    section('Selected publications', '* Equal contribution')
    for paper in papers:
        if paper['year'] < 2024:
            continue
        names = []
        for idx, author in enumerate(paper['authors']):
            *given, surname = author.split()
            abbreviated = ' '.join(n[0] + '.' for n in given) + ' ' + surname
            if surname == 'Roodabeh':
                abbreviated = f'<b>{abbreviated}</b>'
            names.append(abbreviated + ('*' if idx < paper.get('equal', 0) else ''))
        title = f'<link href="https://doi.org/{paper["doi"]}"><b>{escape(paper["title"])}</b></link>'
        paragraph(title, size=9.9, leading=12, gap=1.2)
        citation = ', '.join(names) + f' &nbsp;·&nbsp; {paper["short"]}, {paper["year"]}'
        paragraph(citation, size=9.2, leading=11, gap=5, color=MUTED)

    if y < 20:
        raise ValueError(f'Text would overflow the page ({y:.1f} pt remaining).')
    c.showPage()
    c.save()
    (ROOT / 'files' / 'cv.pdf').write_bytes(buffer.getvalue())


if __name__ == '__main__':
    make_cv()
