#!/usr/bin/env python3
"""Build a printable, contract-style SIE study guide (PDF) from essentials/*.md and CHEAT-SHEET.md.

    python3 print/build_print.py

Needs: python `markdown` and `pypdf`, and Node with Playwright (Chromium) to print the HTML.
Writes print/SIE-Study-Guide.html and print/SIE-Study-Guide.pdf.
"""
import datetime, json, os, pathlib, re, subprocess, sys, tempfile
import markdown
from pypdf import PdfReader, PdfWriter

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "print"
DOC_NO = "SIE-SG-2026-12"
TODAY = datetime.date.today().strftime("%B %-d, %Y")

MD = lambda t: markdown.markdown(t, extensions=["tables", "fenced_code", "sane_lists"])

def roman(n):
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    s = ""
    for v, r in vals:
        while n >= v:
            s += r; n -= v
    return s

def number_sections(html, prefix):
    """Turn <h2>/<h3> into numbered contract sections: Section 4.2, 4.2.1 ..."""
    i = j = 0
    def h(m):
        nonlocal i, j
        level, text = m.group(1), m.group(2)
        if level == "2":
            i += 1; j = 0
            return f'<h2><span class="sn">Section {prefix}.{i}</span>{text}</h2>'
        j += 1
        return f'<h3><span class="sn">{prefix}.{i}.{j}</span>{text}</h3>'
    return re.sub(r"<h([23])>(.*?)</h\1>", h, html)

def purpose_box(html):
    # the "In one line" blockquote becomes the article's statement of purpose
    return re.sub(r"<blockquote>\s*<p><strong>In one line:</strong>\s*(.*?)</p>\s*</blockquote>",
                  r'<div class="purpose"><span class="lbl">Purpose.</span> \1</div>', html, flags=re.S)

# ---------- content ----------
articles = []  # (roman, title, html)
for p in sorted((ROOT / "essentials").glob("*.md")):
    text = p.read_text()
    m = re.match(r"#\s+Chapter (\d+):\s*(.*)", text)
    num, name = int(m.group(1)), m.group(2).strip()
    body = re.sub(r"^#\s+.*\n", "", text, count=1)
    a = num + 1  # Article I holds the exam terms
    html = number_sections(purpose_box(MD(body)), a)
    articles.append((a, name, html))

cheat = (ROOT / "CHEAT-SHEET.md").read_text()
cheat = re.sub(r"^#\s+.*\n", "", cheat, count=1)
sched_a = MD(cheat)
k = 0
def sched_h(m):
    global k
    k += 1
    return f'<h2><span class="sn">A.{k}</span>{m.group(1)}</h2>'
sched_a = re.sub(r"<h2>(.*?)</h2>", sched_h, sched_a)

ART1 = """
<h2><span class="sn">Section 1.1</span>The Examination at a Glance</h2>
<table><thead><tr><th>Term</th><th>Provision</th></tr></thead><tbody>
<tr><td>Questions</td><td>75 scored plus 10 unscored pretest questions (85 total); pretest questions are not identified</td></tr>
<tr><td>Time allowed</td><td>1 hour 45 minutes (105 minutes)</td></tr>
<tr><td>Passing score</td><td>70 (scaled)</td></tr>
<tr><td>Fee</td><td>$100</td></tr>
<tr><td>Eligibility</td><td>Any person aged 18 or older; no firm sponsorship required</td></tr>
<tr><td>Validity of result</td><td>4 years; registration also requires passing a qualification (&ldquo;top-off&rdquo;) exam with firm sponsorship</td></tr>
<tr><td>Retake waiting periods</td><td>30 days after the first and second failed attempts; 180 days after the third and each later failure</td></tr>
<tr><td>Format</td><td>Multiple choice with four options; computer-based at a test center or online proctored</td></tr>
</tbody></table>
<h2><span class="sn">Section 1.2</span>Content Outline and Weighting</h2>
<table><thead><tr><th>Outline section</th><th>Weight</th><th>&asymp; Questions</th><th>Governing Articles</th></tr></thead><tbody>
<tr><td>1. Knowledge of Capital Markets</td><td>16%</td><td>12</td><td>VII (economy and the Fed), XII, XIII, XVI (regulators)</td></tr>
<tr><td>2. Understanding Products and Their Risks</td><td>44%</td><td>33</td><td>II&ndash;X, XV</td></tr>
<tr><td>3. Trading, Customer Accounts and Prohibited Activities</td><td>31%</td><td>23</td><td>XI, XIII (orders), XIV, XV, XVI</td></tr>
<tr><td>4. Overview of the Regulatory Framework</td><td>9%</td><td>7</td><td>XVI</td></tr>
</tbody></table>
<h2><span class="sn">Section 1.3</span>Rules of Construction</h2>
<p>In reading any examination question, the Candidate shall observe the following rules:</p>
<ul>
<li><strong>Read twice.</strong> Read every stem twice before reading the options, and identify what is actually being asked.</li>
<li><strong>Qualifiers control.</strong> The words EXCEPT, NOT, FIRST, MOST and LEAST govern the question; circle them mentally before answering.</li>
<li><strong>Eliminate first.</strong> Strike the two least defensible options before choosing between the remaining two.</li>
<li><strong>No penalty for guessing.</strong> Every question shall be answered; an unanswered question is scored as incorrect.</li>
<li><strong>Pace.</strong> Approximately 1 minute 20 seconds per question leaves at least 10 minutes for review of flagged items.</li>
<li><strong>Best answer.</strong> Where more than one option appears correct, select the one that is most complete and most specific to the facts given.</li>
</ul>
<h2><span class="sn">Section 1.4</span>How to Use This Guide</h2>
<p>Articles II through XVI each correspond to one chapter of the full study guide, condensed to the facts most frequently tested. Each Article states its <em>Purpose</em>, the governing <em>big ideas</em>, the <em>must-know facts</em>, a table of <em>numbers to memorize</em>, applicable <em>formulas</em>, common <em>exam traps</em>, and <em>memory hooks</em>. Schedule A consolidates every number and formula; Schedule B sets out the study plan and examination-day protocol. Upon completing each Article, the Candidate should take the matching 12-question Must-knows check in the study app and record the score in the Progress Register at Exhibit 1.</p>
"""

SCHED_B = """
<h2><span class="sn">B.1</span>Four-Week Study Plan</h2>
<table><thead><tr><th>Week</th><th>Study (Articles)</th><th>Practice</th></tr></thead><tbody>
<tr><td>1</td><td>II&ndash;V: common and preferred stock, debt fundamentals, corporate debt</td><td>Must-knows checks II&ndash;V; chapter quizzes 1&ndash;4</td></tr>
<tr><td>2</td><td>VI&ndash;X: municipal and government debt, the economy, investment companies, alternatives, options</td><td>Must-knows checks VI&ndash;X; first full practice exam (expect 55&ndash;65%)</td></tr>
<tr><td>3</td><td>XI&ndash;XIV: taxes, primary and secondary markets, brokerage accounts and margin</td><td>Must-knows checks XI&ndash;XIV; Practice Exam A under timed conditions</td></tr>
<tr><td>4</td><td>XV&ndash;XVI: retirement and education plans, rules and ethics; review Schedule A daily</td><td>Practice Exam B; random practice exams until consistently 80% or higher</td></tr>
</tbody></table>
<h2><span class="sn">B.2</span>Readiness Standard</h2>
<ul>
<li>Every Must-knows check scored at <strong>85% or higher</strong>.</li>
<li>Practice Exams A and B each scored at <strong>75% or higher</strong>, taken timed and closed-book.</li>
<li>The three most recent random practice exams averaging <strong>80% or higher</strong>.</li>
</ul>
<h2><span class="sn">B.3</span>Examination-Day Protocol</h2>
<ul>
<li><strong>Night before.</strong> Review Schedule A and the Exam Traps of each Article only; no new material.</li>
<li><strong>Identification.</strong> Bring an unexpired government-issued photo ID; arrive 30 minutes early (or complete the online check-in early).</li>
<li><strong>First pass.</strong> Answer every question; flag any that take longer than two minutes and move on.</li>
<li><strong>Second pass.</strong> Return to flagged questions with the time remaining; change an answer only for a specific reason.</li>
<li><strong>Calculations.</strong> Write the formula before the numbers; check that the answer is in the expected direction (for example, a premium bond&rsquo;s YTM is below its coupon).</li>
</ul>
"""

def article_block(a, name, html):
    return (f'<section class="article"><h1><span class="an">Article {roman(a)}</span>{name}</h1>{html}</section>')

toc_rows = [("I", "Definitions and Examination Terms")] + [(roman(a), n) for a, n, _ in articles] + \
           [("Schedule A", "Formulas, Numbers and Dates"), ("Schedule B", "Study Plan and Examination-Day Protocol"),
            ("Exhibit 1", "Progress Register"), ("Execution", "Candidate Acknowledgment")]
toc_keys = ["ARTICLE I\n"] + [f"ARTICLE {roman(a)}\n" for a, _, _ in articles] + \
           ["SCHEDULE A\n", "SCHEDULE B\n", "EXHIBIT 1\n", "EXECUTION\n"]

def toc_html(pages):
    rows = "".join(
        f'<tr><td class="tk">{"Article " + k if k[0] in "IVX" and not k.startswith("Ex") else k}</td>'
        f'<td class="tt"><span>{t}</span></td><td class="tp">{pages[i] if pages else ""}</td></tr>'
        for i, (k, t) in enumerate(toc_rows))
    return f'<section class="toc"><h1 class="plain">Table of Contents</h1><table class="toctab">{rows}</table></section>'

REGISTER = '<section class="article"><h1><span class="an">Exhibit 1</span>Progress Register</h1>' \
    '<p>The Candidate shall record the completion of each Article and the score achieved on its Must-knows check. ' \
    'A score below 85% requires re-reading the Article&rsquo;s Exam Traps and Numbers and retaking the check.</p>' \
    '<table class="register"><thead><tr><th>Article</th><th>Subject</th><th>Date read</th><th>Check score</th><th>Retake</th><th>Initials</th></tr></thead><tbody>' + \
    "".join(f'<tr><td>{roman(a)}</td><td>{n}</td><td></td><td></td><td></td><td></td></tr>' for a, n, _ in articles) + \
    '</tbody></table><h2 class="plain">Practice Examination Record</h2><table class="register"><thead><tr><th>Exam</th><th>Date</th><th>Score</th><th>Weakest section</th><th>Initials</th></tr></thead><tbody>' + \
    "".join(f'<tr><td>{e}</td><td></td><td></td><td></td><td></td></tr>' for e in ["Practice Exam A", "Practice Exam B", "Random exam 1", "Random exam 2", "Random exam 3", "Random exam 4"]) + \
    '</tbody></table></section>'

EXECUTION = '''<section class="article"><h1><span class="an">Execution</span>Candidate Acknowledgment</h1>
<p>IN WITNESS WHEREOF, the Candidate has read this Study Guide, agrees to complete each Article and its Must-knows check in accordance with Schedule B, and commits to sit for the Securities Industry Essentials examination on or before the Target Examination Date stated below.</p>
<table class="sig"><tr><td><div class="line"></div>Candidate signature</td><td><div class="line"></div>Date</td></tr>
<tr><td><div class="line"></div>Printed name</td><td><div class="line"></div>Target examination date</td></tr>
<tr><td><div class="line"></div>Accountability partner (optional)</td><td><div class="line"></div>Date</td></tr></table>
<p class="fine">This Study Guide is independent educational material prepared for personal study. It is not published, endorsed or reviewed by FINRA, the SEC, the MSRB or any test provider, and it is not legal, tax or investment advice. Figures that change annually are stated as of the Effective Date; confirm current examination details at finra.org before scheduling.</p></section>'''

COVER = f'''<div class="cover">
<div class="rule"></div>
<p class="kicker">Study Agreement and Reference Manual</p>
<h1 class="ct">Securities Industry Essentials<br>(SIE) Examination</h1>
<p class="sub">Comprehensive Study Guide</p>
<div class="rule"></div>
<table class="meta">
<tr><td>Document No.</td><td>{DOC_NO}</td></tr>
<tr><td>Effective Date</td><td>{TODAY}</td></tr>
<tr><td>Prepared for</td><td><div class="line"></div>(the &ldquo;Candidate&rdquo;)</td></tr>
<tr><td>Target Exam Date</td><td><div class="line"></div></td></tr>
</table>
<div class="recitals">
<h2 class="plain">Recitals</h2>
<p><b>WHEREAS</b>, the Candidate intends to sit for the Securities Industry Essentials (&ldquo;SIE&rdquo;) examination administered by the Financial Industry Regulatory Authority (&ldquo;FINRA&rdquo;), consisting of 75 scored questions and 10 unscored pretest questions to be completed within 105 minutes, with a passing score of 70;</p>
<p><b>WHEREAS</b>, the examination tests knowledge of capital markets, products and their risks, trading and customer accounts, prohibited activities, and the regulatory framework, in the proportions set out in Section 1.2;</p>
<p><b>WHEREAS</b>, the Candidate desires a single printed reference that sets out, in an orderly and numbered form, the facts, figures, formulas and rules most likely to be tested;</p>
<p><b>NOW, THEREFORE</b>, the Candidate agrees to study the Articles and Schedules that follow, complete the Progress Register at Exhibit 1, and execute the Candidate Acknowledgment.</p>
</div>
<p class="fine">Independent study material. Not affiliated with or endorsed by FINRA.</p>
</div>'''

CSS = """
@page { size: Letter; margin: 0.95in 1in 0.9in 1in; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Liberation Serif', 'Times New Roman', serif; font-size: 10.8pt; line-height: 1.42; color: #111; margin: 0; }
p { margin: 0 0 7pt; text-align: justify; hyphens: auto; }
strong, b { font-weight: 700; }
h1, h2, h3 { font-weight: 700; page-break-after: avoid; break-after: avoid; }
.article { page-break-before: always; break-before: page; }
.article > h1 { text-align: center; font-size: 13pt; letter-spacing: .06em; text-transform: uppercase; margin: 0 0 12pt;
  padding: 7pt 0; border-top: 2.2pt double #111; border-bottom: 2.2pt double #111; }
.article > h1 .an { display: block; font-size: 10pt; letter-spacing: .18em; margin-bottom: 2pt; }
h2 { font-size: 11.2pt; margin: 14pt 0 6pt; padding-bottom: 2pt; border-bottom: .6pt solid #777; }
h2 .sn, h3 .sn { margin-right: 8pt; font-variant: small-caps; letter-spacing: .03em; }
h3 { font-size: 10.8pt; font-style: italic; margin: 10pt 0 4pt; }
h1.plain, h2.plain { text-align: left; border: none; text-transform: none; letter-spacing: 0; padding: 0; }
.purpose { border: .8pt solid #111; border-left: 4pt solid #111; padding: 7pt 10pt; margin: 0 0 10pt; font-size: 11pt; }
.purpose .lbl { font-weight: 700; font-variant: small-caps; letter-spacing: .05em; margin-right: 4pt; }
/* lettered clauses (a), (b) ... and roman (i), (ii) for numbered lists */
ul { list-style: none; counter-reset: clause; padding-left: 26pt; margin: 0 0 8pt; }
ul > li { counter-increment: clause; position: relative; margin: 0 0 3.5pt; text-align: justify; }
ul > li::before { content: "(" counter(clause, lower-alpha) ")"; position: absolute; left: -24pt; width: 20pt; text-align: right; }
ol { list-style: none; counter-reset: rc; padding-left: 28pt; margin: 0 0 8pt; }
ol > li { counter-increment: rc; position: relative; margin: 0 0 4pt; text-align: justify; }
ol > li::before { content: "(" counter(rc, lower-roman) ")"; position: absolute; left: -28pt; width: 24pt; text-align: right; }
li p { margin: 0; }
table { width: 100%; border-collapse: collapse; margin: 4pt 0 10pt; font-size: 9.6pt; line-height: 1.3; page-break-inside: auto; }
tr { page-break-inside: avoid; break-inside: avoid; }
th, td { border: .6pt solid #333; padding: 3.5pt 5pt; vertical-align: top; text-align: left; }
thead th { background: #e6e6e6; font-weight: 700; }
thead { display: table-header-group; }
pre { border: .6pt solid #333; background: #f4f4f4; padding: 6pt 8pt; margin: 4pt 0 6pt; white-space: pre-wrap; page-break-inside: avoid; }
code { font-family: 'Liberation Mono', monospace; font-size: 9.2pt; }
em { font-style: italic; }
.fine { font-size: 8.6pt; color: #333; text-align: left; }
/* cover */
.cover { padding-top: .4in; }
.cover .rule { border-top: 2.5pt double #111; margin: 10pt 0; }
.cover .kicker { text-align: center; font-variant: small-caps; letter-spacing: .2em; font-size: 11pt; margin: 6pt 0; }
.cover h1.ct { text-align: center; font-size: 25pt; line-height: 1.2; margin: 8pt 0 4pt; text-transform: uppercase; letter-spacing: .04em; }
.cover .sub { text-align: center; font-size: 14pt; font-style: italic; margin: 0 0 6pt; }
.cover table.meta { width: 72%; margin: 18pt auto 16pt; font-size: 10.6pt; }
.cover table.meta td { border: none; padding: 4pt 4pt; }
.cover table.meta td:first-child { width: 36%; font-variant: small-caps; letter-spacing: .05em; font-weight: 700; }
.line { border-bottom: .7pt solid #111; height: 16pt; margin-bottom: 2pt; }
.recitals { margin-top: 8pt; }
.recitals h2 { text-align: center; font-variant: small-caps; letter-spacing: .15em; font-size: 12pt; border: none; }
.recitals p { margin-bottom: 6pt; }
/* toc */
.toc h1 { font-size: 14pt; text-align: center; text-transform: uppercase; letter-spacing: .1em; margin: 0 0 14pt; }
table.toctab { font-size: 10.8pt; }
table.toctab td { border: none; padding: 3.2pt 2pt; }
table.toctab td.tk { width: 92pt; font-variant: small-caps; letter-spacing: .04em; font-weight: 700; }
table.toctab td.tt { position: relative; overflow: hidden; white-space: nowrap; }
table.toctab td.tt span { background: #fff; padding-right: 4pt; position: relative; z-index: 1; }
table.toctab td.tt::after { content: ""; position: absolute; left: 0; right: 0; bottom: 6pt; border-bottom: 1pt dotted #555; }
table.toctab td.tp { width: 30pt; text-align: right; }
/* register + signature */
table.register td { height: 21pt; }
table.register td:nth-child(2) { width: 34%; }
table.sig { margin-top: 18pt; }
table.sig td { border: none; padding: 14pt 14pt 4pt 0; font-size: 9.6pt; width: 50%; }
"""

def page_html(body, title="SIE Study Guide"):
    return f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>'

def body_html(pages):
    parts = [toc_html(pages),
             f'<section class="article"><h1><span class="an">Article I</span>Definitions and Examination Terms</h1>{ART1}</section>']
    parts += [article_block(a, n, h) for a, n, h in articles]
    parts += [f'<section class="article"><h1><span class="an">Schedule A</span>Formulas, Numbers and Dates</h1>{sched_a}</section>',
              f'<section class="article"><h1><span class="an">Schedule B</span>Study Plan and Examination-Day Protocol</h1>{SCHED_B}</section>',
              REGISTER, EXECUTION]
    return page_html("".join(parts))

HEADER = ('<div style="width:100%;font-family:Liberation Serif,serif;font-size:8pt;color:#333;margin:0 1in;'
          'display:flex;justify-content:space-between;border-bottom:.5pt solid #777;padding-bottom:3pt">'
          '<span>SIE Examination &mdash; Comprehensive Study Guide</span><span>Document No. ' + DOC_NO + '</span></div>')
FOOTER = ('<div style="width:100%;font-family:Liberation Serif,serif;font-size:8pt;color:#333;margin:0 1in;'
          'display:flex;justify-content:space-between;align-items:center">'
          '<span>Independent study material &middot; not affiliated with FINRA</span>'
          '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span>'
          '<span>Initials: <span style="display:inline-block;width:34pt;border-bottom:.5pt solid #333">&nbsp;</span></span></div>')

PRINT_JS = r"""
const { chromium } = require(process.env.PW_MODULE || 'playwright');
const [,, html, pdf, header, footer, withHF] = process.argv;
(async () => {
  const fs = require('fs');
  const b = await chromium.launch(fs.existsSync('/opt/pw-browsers/chromium') ? {executablePath:'/opt/pw-browsers/chromium'} : {});
  const p = await b.newPage();
  await p.goto('file://' + html, {waitUntil: 'load'});
  const hf = withHF === '1';
  await p.pdf({path: pdf, format: 'Letter', preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: hf, headerTemplate: hf ? fs.readFileSync(header, 'utf8') : '<span></span>',
    footerTemplate: hf ? fs.readFileSync(footer, 'utf8') : '<span></span>'});
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""

def render(html, pdf, hf):
    tmp = pathlib.Path(tempfile.mkdtemp())
    (tmp / "p.html").write_text(html); (tmp / "h.html").write_text(HEADER); (tmp / "f.html").write_text(FOOTER)
    (tmp / "print.js").write_text(PRINT_JS)
    env = dict(os.environ)
    subprocess.run(["node", str(tmp / "print.js"), str(tmp / "p.html"), str(pdf), str(tmp / "h.html"), str(tmp / "f.html"), "1" if hf else "0"],
                   check=True, env=env)

def find_pages(pdf):
    """Page number (1-based, body numbering) where each Article/Schedule heading first appears after the TOC."""
    # extracted heading text is letter-spaced ("A R T I C L E  I I"), so compare lines with spaces removed
    lines = [{re.sub(r"\s+", "", l).upper() for l in (pg.extract_text() or "").splitlines()}
             for pg in PdfReader(str(pdf)).pages]
    out = []
    for key in toc_keys:
        label = re.sub(r"\s+", "", key).upper()
        out.append(next((i + 1 for i, ls in enumerate(lines) if i > 0 and label in ls), ""))
    return out

if __name__ == "__main__":
    work = pathlib.Path(tempfile.mkdtemp())
    body1 = work / "body1.pdf"
    render(body_html(None), body1, True)            # pass 1: find where each Article starts
    pages = find_pages(body1)
    missing = [toc_rows[i][0] for i, p in enumerate(pages) if not p]
    if missing:
        print("warning: TOC pages not found for", missing, file=sys.stderr)
    body = work / "body.pdf"
    final_html = body_html(pages)
    render(final_html, body, True)                  # pass 2: TOC with page numbers
    cover = work / "cover.pdf"
    render(page_html(COVER), cover, False)
    w = PdfWriter()
    for f in (cover, body):
        for pg in PdfReader(str(f)).pages:
            w.add_page(pg)
    w.add_metadata({"/Title": "SIE Examination — Comprehensive Study Guide", "/Subject": "Securities Industry Essentials study guide"})
    OUT.mkdir(exist_ok=True)
    with open(OUT / "SIE-Study-Guide.pdf", "wb") as fh:
        w.write(fh)
    (OUT / "SIE-Study-Guide.html").write_text(page_html(COVER + final_html.split("<body>", 1)[1].rsplit("</body>", 1)[0]))
    n = len(PdfReader(str(OUT / "SIE-Study-Guide.pdf")).pages)
    print(f"wrote print/SIE-Study-Guide.pdf ({n} pages); TOC pages: {dict(zip([r[0] for r in toc_rows], pages))}")
