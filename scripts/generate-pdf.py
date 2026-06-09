import markdown
from weasyprint import HTML, CSS
from pathlib import Path

CSS_STYLE = """
@page {
    margin: 1.5cm 1.5cm 1.5cm 1.5cm;
    size: A4;
}
body {
    font-family: 'Helvetica Neue', Arial, sans-serif;
    font-size: 10pt;
    line-height: 1.45;
    color: #1a1a1a;
}
h1 {
    font-size: 20pt;
    color: #1F569A;
    margin: 0 0 3px 0;
    font-weight: 700;
}
h2 {
    font-size: 10.5pt;
    color: #1F569A;
    font-weight: 700;
    text-transform: uppercase;
    border-bottom: 1.5px solid #1F569A;
    padding-bottom: 2px;
    margin: 26px 0 8px 0;
}
h3 {
    font-size: 10pt;
    font-weight: 700;
    margin: 14px 0 2px 0;
}
p { margin: 2px 0; }
hr { display: none; }
ul { margin: 4px 0; padding-left: 16px; }
li { margin: 2px 0; }
code {
    font-family: 'Courier New', monospace;
    font-size: 9pt;
    color: #444;
    background: #f4f4f4;
    padding: 1px 3px;
    border-radius: 2px;
}
table {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0;
    font-size: 10pt;
}
th, td {
    text-align: left;
    padding: 3px 6px;
    border: 1px solid #ddd;
    vertical-align: top;
}
th {
    background: #f0f4fa;
    font-weight: 600;
    color: #1F569A;
}
tr:nth-child(even) td { background: #fafbfd; }
strong { font-weight: 600; }
.page-break { page-break-before: always; }
"""

base = Path(__file__).parent.parent

for lang in ["ru", "en"]:
    src = base / f"resume-Ataru-K-{lang}.md"
    dst = base / f"resume-Ataru-K-{lang}.pdf"

    md_text = src.read_text(encoding="utf-8")
    html_body = markdown.markdown(md_text, extensions=["tables", "fenced_code"])
    html_full = f'<!DOCTYPE html><html><head><meta charset="utf-8"></head><body>{html_body}</body></html>'

    HTML(string=html_full, base_url=str(base)).write_pdf(
        str(dst), stylesheets=[CSS(string=CSS_STYLE)]
    )
    print(f"Generated: {dst.name}")
