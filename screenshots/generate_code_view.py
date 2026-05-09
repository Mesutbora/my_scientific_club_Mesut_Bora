"""Genereer een IDE-stijl HTML overzicht van de 4 sleutel-bestanden voor screenshot."""

from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "my_scientific_club" / "scientific_app"

FILES = [
    ("views.py", APP / "views.py"),
    ("models.py", APP / "models.py"),
    ("urls.py", APP / "urls.py"),
    ("templates/index.html", APP / "templates" / "index.html"),
]

formatter = HtmlFormatter(style="monokai", linenos="table", noclasses=False, nowrap=False)
css = formatter.get_style_defs(".highlight")

panels = []
for label, path in FILES:
    code = path.read_text(encoding="utf-8")
    lexer = get_lexer_for_filename(label, code)
    body = highlight(code, lexer, formatter)
    panels.append(
        f"""
        <section class='panel'>
            <header class='panel-header'>
                <span class='dot red'></span><span class='dot yellow'></span><span class='dot green'></span>
                <span class='filename'>scientific_app/{label}</span>
            </header>
            {body}
        </section>
        """
    )

html = f"""<!DOCTYPE html>
<html lang='nl'><head><meta charset='UTF-8'><title>scientific_app - source files</title>
<style>
    body {{
        margin: 0;
        background: #1e1e1e;
        font-family: Consolas, 'Courier New', monospace;
        color: #e6e6e6;
        padding: 18px;
    }}
    h1 {{
        color: #9cdcfe;
        font-size: 18px;
        font-weight: 600;
        margin: 0 0 14px 0;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    .grid {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 14px;
    }}
    .panel {{
        background: #272822;
        border: 1px solid #3c3c3c;
        border-radius: 8px;
        overflow: hidden;
        box-shadow: 0 2px 6px rgba(0,0,0,0.4);
    }}
    .panel-header {{
        background: #3c3c3c;
        padding: 8px 12px;
        font-size: 13px;
        color: #d4d4d4;
        display: flex;
        align-items: center;
        gap: 6px;
        font-family: 'Segoe UI', Arial, sans-serif;
    }}
    .filename {{ margin-left: 8px; }}
    .dot {{ width: 12px; height: 12px; border-radius: 50%; display: inline-block; }}
    .dot.red {{ background: #ff5f57; }}
    .dot.yellow {{ background: #febc2e; }}
    .dot.green {{ background: #28c840; }}
    .highlight {{
        margin: 0;
        padding: 10px 12px;
        font-size: 12px;
        line-height: 1.45;
        overflow: auto;
        max-height: 460px;
    }}
    .highlight pre {{ margin: 0; }}
    table.highlighttable {{ border-collapse: collapse; width: 100%; }}
    table.highlighttable td.linenos {{
        color: #6a737d;
        padding-right: 10px;
        text-align: right;
        user-select: none;
        border-right: 1px solid #3c3c3c;
    }}
    table.highlighttable td.code {{ padding-left: 10px; width: 100%; }}
    {css}
</style></head>
<body>
    <h1>my_scientific_club / scientific_app - source files</h1>
    <div class='grid'>
        {''.join(panels)}
    </div>
</body></html>
"""

out = ROOT / "screenshots" / "code_view.html"
out.write_text(html, encoding="utf-8")
print(f"Wrote {out}")
