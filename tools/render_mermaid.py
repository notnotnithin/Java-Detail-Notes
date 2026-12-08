#!/usr/bin/env python3
"""Render Notes/diagrams/src/*.mmd to dark-mode PNGs in Notes/diagrams/.

Each source renders to the PNG with the same base name, so the notes need no edits.
Hand-drawn diagrams (a src/<name>.html file next to the .mmd) are skipped here;
they are exported with the diagram-design skill's scripts/export_png.py instead.

Setup (once):
    cd tools && npm install            # pinned Mermaid from package.json
    python3 -m venv .venv && .venv/bin/pip install playwright
    .venv/bin/playwright install chromium

Usage:
    python3 tools/render_mermaid.py                 # render every .mmd
    python3 tools/render_mermaid.py 09_ 22_23_24    # only names starting with these
    python3 tools/render_mermaid.py --out /tmp/x    # write somewhere else (previews)

Palette (diagram-design dark skin): paper #2d3142, node fill #393e53, ink #f5f5f5,
muted #bfc0c0, soft #949eb2, accent #f08a59. Fonts: Geist / Geist Mono.

Source colours are never rendered as-is. Every `classDef` / `style` line is rewritten
to the palette by the hue of its fill (see map_style): reds (warnings, "not allowed",
deleted) and yellows (highlighted / focal nodes) become an accent outline, greens (the good/allowed case) become an ink
outline, blues (interfaces / abstract types) become a dashed outline on paper,
everything else becomes the plain node style. No light fill or dark text
survives.

Fonts are loaded and `document.fonts.ready` awaited before Mermaid runs, and the
CSS never changes font size or weight, because Mermaid measures labels before the
theme CSS applies.
"""
from __future__ import annotations

import argparse
import colorsys
import json
import pathlib
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "Notes" / "diagrams" / "src"
OUT = ROOT / "Notes" / "diagrams"
MERMAID_JS = pathlib.Path(__file__).resolve().parent / "node_modules" / "mermaid" / "dist" / "mermaid.min.js"
SCALE = 2

PAPER = "#2d3142"
NODE = "#393e53"
INK = "#f5f5f5"
MUTED = "#bfc0c0"
SOFT = "#949eb2"
ACCENT = "#f08a59"
SANS = "Geist, system-ui, sans-serif"
MONO = "'Geist Mono', ui-monospace, monospace"

NODE_STYLE = f"fill:{NODE},stroke:{MUTED},stroke-width:1px,color:{INK}"
STYLE_FOR = {
    "accent": f"fill:{NODE},stroke:{ACCENT},stroke-width:1px,color:{INK}",
    "good": f"fill:{NODE},stroke:{INK},stroke-width:1px,color:{INK}",
    # blue source fills mark interfaces / abstract types: dashed outline on paper
    "iface": f"fill:{PAPER},stroke:{MUTED},stroke-width:1px,stroke-dasharray:5 3,color:{INK}",
    "plain": NODE_STYLE,
}

THEME_VARIABLES = {
    "darkMode": True,
    "background": PAPER,
    "fontFamily": SANS,
    "primaryColor": NODE,
    "primaryTextColor": INK,
    "primaryBorderColor": MUTED,
    "secondaryColor": NODE,
    "secondaryTextColor": INK,
    "secondaryBorderColor": MUTED,
    "tertiaryColor": NODE,
    "tertiaryTextColor": INK,
    "tertiaryBorderColor": MUTED,
    "mainBkg": NODE,
    "nodeBorder": MUTED,
    "nodeTextColor": INK,
    "textColor": INK,
    "titleColor": INK,
    "lineColor": MUTED,
    "defaultLinkColor": MUTED,
    "edgeLabelBackground": PAPER,
    "clusterBkg": PAPER,
    "clusterBorder": "rgba(191,192,192,0.45)",
    # sequence
    "actorBkg": NODE,
    "actorBorder": MUTED,
    "actorTextColor": INK,
    "actorLineColor": "rgba(191,192,192,0.45)",
    "signalColor": MUTED,
    "signalTextColor": INK,
    "labelBoxBkgColor": NODE,
    "labelBoxBorderColor": MUTED,
    "labelTextColor": INK,
    "loopTextColor": INK,
    "noteBkgColor": NODE,
    "noteBorderColor": SOFT,
    "noteTextColor": INK,
    "activationBkgColor": NODE,
    "activationBorderColor": MUTED,
    "sequenceNumberColor": PAPER,
    # state
    "stateBkg": NODE,
    "stateLabelColor": INK,
    "compositeBackground": PAPER,
    "compositeTitleBackground": PAPER,
    "compositeBorder": "rgba(191,192,192,0.45)",
    "innerEndBackground": MUTED,
    "specialStateColor": MUTED,
    "transitionColor": MUTED,
    "transitionLabelColor": INK,
    # class
    "classText": INK,
    # gantt
    "sectionBkgColor": "rgba(245,245,245,0.04)",
    "altSectionBkgColor": PAPER,
    "sectionBkgColor2": "rgba(245,245,245,0.04)",
    "taskBkgColor": NODE,
    "taskBorderColor": MUTED,
    "taskTextColor": INK,
    "taskTextLightColor": INK,
    "taskTextDarkColor": INK,
    "taskTextOutsideColor": INK,
    "taskTextClickableColor": INK,
    "activeTaskBkgColor": NODE,
    "activeTaskBorderColor": ACCENT,
    "doneTaskBkgColor": NODE,
    "doneTaskBorderColor": SOFT,
    "critBkgColor": NODE,
    "critBorderColor": ACCENT,
    "gridColor": "rgba(191,192,192,0.25)",
    "todayLineColor": ACCENT,
    # mindmap / git / pie fallbacks so nothing defaults to a light hue
    **{f"cScale{i}": NODE for i in range(12)},
    **{f"cScaleLabel{i}": INK for i in range(12)},
    **{f"cScalePeer{i}": MUTED for i in range(12)},
}

# Shape and colour only: no font-size / font-weight here (Mermaid measures text first).
THEME_CSS = f"""
  .node rect, .node polygon, .node circle, .node ellipse, .node path,
  rect.actor, .classGroup rect, .statediagram-state rect, .note rect, rect.note {{
    stroke-width: 1px !important; filter: none !important;
  }}
  .node rect, rect.actor, .classGroup rect, .statediagram-state rect.basic,
  .note rect, rect.note, .node .label-container {{ rx: 7px; ry: 7px; }}
  .cluster rect {{ rx: 8px; ry: 8px; stroke-dasharray: 4 3; stroke-width: 1px !important; filter: none !important; }}
  rect, path, polygon, circle, g {{ filter: none !important; }}
  .cluster-label, .cluster-label span, .cluster-label p, .cluster text {{ color: {MUTED} !important; fill: {MUTED} !important; }}
  .edgeLabel, .edgeLabel p, .edgeLabel span, .labelBkg {{ background-color: {PAPER} !important; color: {INK} !important; }}
  .edgeLabel rect {{ fill: {PAPER} !important; opacity: 1 !important; }}
  .flowchart-link, .edgePath path, .relation, .transition, .messageLine0, .messageLine1 {{ stroke-width: 1.5px; }}
  .flowchart-link.edge-thickness-thick, path.edge-thickness-thick {{ stroke-width: 3px !important; }}
  .marker, marker path {{ fill: {MUTED} !important; stroke: {MUTED} !important; }}
  /* UML generalisation / aggregation heads are hollow: paper fill, muted outline */
  marker.extension > *, marker.aggregation > * {{ fill: {PAPER} !important; stroke: {MUTED} !important; }}
  .grid .tick line {{ stroke: rgba(191,192,192,0.25) !important; }}
  .grid .tick text, .sectionTitle, .titleText {{ fill: {MUTED} !important; }}
  .titleText {{ fill: {INK} !important; }}
  .task {{ rx: 4px; ry: 4px; stroke-width: 1px !important; }}
  code, .mono {{ font-family: {MONO}; }}
  * {{ box-shadow: none !important; text-shadow: none !important; }}
"""

CONFIG = {
    "startOnLoad": False,
    "theme": "base",
    "themeVariables": THEME_VARIABLES,
    "themeCSS": THEME_CSS,
    "securityLevel": "strict",
    "fontFamily": SANS,
    # Mermaid 12 defaults wrappingWidth/minNodeWidth to 120, which wraps short labels
    # and forces equal-width nodes; size nodes to their text like the originals.
    "flowchart": {"curve": "rounded", "edgeCornerRadius": 8, "useMaxWidth": False, "htmlLabels": True,
                  "wrappingWidth": 400, "minNodeWidth": 0, "nodeSpacing": 48, "rankSpacing": 56},
    "sequence": {"useMaxWidth": False, "mirrorActors": False},
    "class": {"useMaxWidth": False},
    "state": {"useMaxWidth": False},
    "mindmap": {"useMaxWidth": False},
    "gantt": {"useMaxWidth": False, "useWidth": 1240},
}

PAGE = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>html,body{{margin:0;background:{PAPER};}} #out{{display:inline-block;padding:24px;background:{PAPER};}}</style>
<script src="{MERMAID_JS.as_uri()}"></script></head><body><div id="out"></div></body></html>"""

HEX_RE = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")


def tone(props: str) -> str:
    """Classify a source style by the hue of its fill (or stroke if no fill)."""
    m = re.search(r"fill\s*:\s*(#[0-9a-fA-F]{3,6})", props) or re.search(r"stroke\s*:\s*(#[0-9a-fA-F]{3,6})", props)
    if not m:
        return "plain"
    h = m.group(1)[1:]
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    hue *= 360
    if sat < 0.15:
        return "plain"
    if hue < 70 or hue >= 330:  # reds (warning) and yellows (highlight) are both focal
        return "accent"
    if 80 <= hue < 170:
        return "good"
    if 190 <= hue < 245:
        return "iface"
    return "plain"


def map_style(src: str) -> tuple[str, dict[str, str]]:
    """Rewrite classDef/style lines to the palette. Returns new source + {name: tone}."""
    tones: dict[str, str] = {}
    out = []
    for line in src.splitlines():
        m = re.match(r"^(\s*)(classDef|style)\s+(\S+)\s+(.*)$", line)
        if m:
            indent, kw, name, props = m.groups()
            t = tone(props)
            tones[f"{kw} {name}"] = t
            line = f"{indent}{kw} {name} {STYLE_FOR[t]}"
        elif re.match(r"^\s*linkStyle\b", line):
            line = HEX_RE.sub(MUTED, line)
        out.append(line)
    return "\n".join(out) + "\n", tones


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prefixes", nargs="*", help="only render sources whose name starts with one of these")
    ap.add_argument("--out", type=pathlib.Path, default=OUT, help="output folder (default: Notes/diagrams)")
    args = ap.parse_args()
    if not MERMAID_JS.exists():
        print("Mermaid missing: run `npm install` in tools/", file=sys.stderr)
        return 2
    sources = sorted(p for p in SRC.glob("*.mmd") if not p.with_suffix(".html").exists())
    if args.prefixes:
        sources = [p for p in sources if p.stem.startswith(tuple(args.prefixes))]
    args.out.mkdir(parents=True, exist_ok=True)
    page_file = pathlib.Path(__file__).resolve().parent / ".render-page.html"
    page_file.write_text(PAGE, encoding="utf-8")
    failures = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(device_scale_factor=SCALE, viewport={"width": 1600, "height": 1000})
        page.goto(page_file.as_uri(), wait_until="networkidle")
        page.evaluate(
            """async () => {
                await Promise.all(['400','500','600'].map(w => document.fonts.load(w + ' 16px Geist')));
                await document.fonts.load('400 16px "Geist Mono"');
                await document.fonts.ready;
            }"""
        )
        if not page.evaluate("document.fonts.check('16px Geist')"):
            print("warning: Geist did not load; output would use a fallback font", file=sys.stderr)
            return 3
        page.evaluate(f"mermaid.initialize({json.dumps(CONFIG)})")
        for i, src in enumerate(sources):
            text, tones = map_style(src.read_text(encoding="utf-8"))
            accents = sum(1 for t in tones.values() if t == "accent")
            try:
                page.evaluate(
                    """async ([id, text]) => {
                        const out = document.getElementById('out');
                        out.innerHTML = '';
                        const { svg } = await mermaid.render(id, text);
                        out.innerHTML = svg;
                        await document.fonts.ready;
                        // Subgraph titles are painted before edges, so an edge can run
                        // through a title. Re-append them last, on an opaque paper mask.
                        const root = out.querySelector('svg g.root') || out.querySelector('svg > g');
                        if (root) for (const lab of out.querySelectorAll('.cluster-label')) {
                            const box = lab.getBBox();
                            const ctm = lab.getCTM(), rctm = root.getCTM();
                            const m = rctm.inverse().multiply(ctm);
                            const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
                            g.setAttribute('class', 'lifted-cluster-label');
                            g.setAttribute('transform', `matrix(${m.a},${m.b},${m.c},${m.d},${m.e},${m.f})`);
                            // Keep the mask inside the subgraph's border so it never cuts the sides.
                            let x0 = box.x - 6, x1 = box.x + box.width + 6;
                            const crect = lab.closest('.cluster')?.querySelector('rect');
                            if (crect) {
                                const cb = crect.getBBox();
                                const cm = rctm.inverse().multiply(crect.getCTM());
                                const left = cb.x + cm.e - m.e + 2, right = cb.x + cb.width + cm.e - m.e - 2;
                                x0 = Math.max(x0, left); x1 = Math.min(x1, right);
                            }
                            const mask = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
                            for (const [k, v] of Object.entries({x: x0, y: box.y, width: Math.max(0, x1 - x0),
                                    height: box.height, rx: 3, fill: getComputedStyle(document.body).backgroundColor}))
                                mask.setAttribute(k, v);
                            lab.removeAttribute('transform');
                            g.append(mask, lab);
                            root.append(g);
                        }
                    }""",
                    [f"d{i}", text],
                )
                dest = args.out / f"{src.stem}.png"
                page.locator("#out").screenshot(path=str(dest))
                note = f"  ({accents} accent style)" if accents else ""
                print(f"ok    {src.stem}{note}")
            except Exception as exc:  # report and continue
                failures.append(src.stem)
                print(f"FAIL  {src.stem}: {str(exc).splitlines()[0]}", file=sys.stderr)
        browser.close()
    page_file.unlink(missing_ok=True)
    print(f"\n{len(sources) - len(failures)} rendered, {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
