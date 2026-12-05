"""Shared helpers for the two-language report: language switch, SVG primitives, charts, page shell."""
import html

LANG = "ko"


def set_lang(lang):
    global LANG
    LANG = lang


def L(ko, en):
    """Pick the string for the language being rendered."""
    return ko if LANG == "ko" else en


def esc(s):
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- SVG primitives

def svg(w, h, body, title, cls="dg"):
    return (
        f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}" '
        f'xmlns="http://www.w3.org/2000/svg" class="{cls}"><title>{esc(title)}</title>{body}</svg>'
    )


def text(x, y, s, cls="t", anchor="start", lh=16):
    lines = str(s).split("\n")
    if len(lines) == 1:
        return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>'
    out = f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">'
    for i, line in enumerate(lines):
        out += f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{esc(line)}</tspan>'
    return out + "</text>"


def box(x, y, w, h, title, sub=None, cls="b0", r=10, tcls="th", scls="ts"):
    """Rounded box with a centred title and optional smaller sub-lines."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>'
    cx = x + w / 2
    tl = title.split("\n") if title else []
    sl = sub.split("\n") if sub else []
    total = len(tl) * 17 + len(sl) * 15 + (3 if (sl and tl) else 0)
    ty = y + h / 2 - total / 2 + 13
    if tl:
        out += text(cx, ty, title, tcls, "middle", 17)
    if sl:
        out += text(cx, ty + len(tl) * 17 + (3 if tl else 0), sub, scls, "middle", 15)
    return out


def arrow(x1, y1, x2, y2, kind="n", label=None, lx=None, ly=None, dash=False, anchor="middle"):
    """Straight arrow. kind: n(neutral) b(blue) o(orange) r(red) g(green)."""
    d = ' stroke-dasharray="5 4"' if dash else ""
    out = (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="ar ar-{kind}"{d} '
        f'marker-end="url(#ah-{kind})"/>'
    )
    if label:
        if lx is None:
            lx = (x1 + x2) / 2
        if ly is None:
            ly = (y1 + y2) / 2 - 6
        out += text(lx, ly, label, "tl", anchor, 14)
    return out


def parrow(d, kind="n", dash=False):
    """Arrow along an arbitrary path."""
    ds = ' stroke-dasharray="5 4"' if dash else ""
    return f'<path d="{d}" class="ar ar-{kind}" fill="none"{ds} marker-end="url(#ah-{kind})"/>'


def pill(x, y, w, s, cls="pl"):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" class="{cls}"/>'
        + text(x + w / 2, y + 15, s, "tp", "middle")
    )


MARKERS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
<marker id="ah-n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk-n"/></marker>
<marker id="ah-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk-b"/></marker>
<marker id="ah-o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk-o"/></marker>
<marker id="ah-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk-r"/></marker>
<marker id="ah-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mk-g"/></marker>
</defs></svg>"""


# ---------------------------------------------------------------- charts

def _bar(x, y, w, h, cls, tip):
    """Horizontal bar: square at the baseline (left), 4px rounded data end."""
    w = max(w, 0)
    if w < 5:
        return f'<rect x="{x}" y="{y}" width="{max(w, 1.5)}" height="{h}" class="{cls}"><title>{esc(tip)}</title></rect>'
    r = 4
    d = (
        f"M{x} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}"
        f"A{r} {r} 0 0 1 {x + w - r} {y + h}H{x}Z"
    )
    return f'<path d="{d}" class="{cls}"><title>{esc(tip)}</title></path>'


def hbars(rows, title, vmax=None, w=760, label_w=230, bar_h=18, gap=14, fmt=None, ticks=None, unit=""):
    """Single-series horizontal bars. rows: (label, value, cls, value_label|None, sublabel|None)."""
    fmt = fmt or (lambda v: f"{v:g}")
    vmax = vmax or max(r[1] for r in rows) * 1.08
    px = label_w
    pw = w - label_w - 90
    top = 10 if not ticks else 26
    h = top + len(rows) * (bar_h + gap) + 6
    out = ""
    if ticks:
        for tv in ticks:
            tx = px + pw * tv / vmax
            out += f'<line x1="{tx}" y1="{top - 6}" x2="{tx}" y2="{h - 6}" class="grid"/>'
            out += text(tx, top - 10, f"{fmt(tv)}", "tx", "middle")
    out += f'<line x1="{px}" y1="{top - 6}" x2="{px}" y2="{h - 6}" class="axis"/>'
    y = top
    for row in rows:
        label, v, cls = row[0], row[1], row[2]
        vlabel = row[3] if len(row) > 3 and row[3] else f"{fmt(v)}{unit}"
        sub = row[4] if len(row) > 4 else None
        if sub:
            out += text(px - 10, y + bar_h / 2 - 2, label, "t", "end")
            out += text(px - 10, y + bar_h / 2 + 12, sub, "tx", "end")
        else:
            out += text(px - 10, y + bar_h / 2 + 4.5, label, "t", "end")
        bw = pw * v / vmax
        out += _bar(px, y, bw, bar_h, cls, f"{label}: {vlabel}")
        out += text(px + bw + 8, y + bar_h / 2 + 4.5, vlabel, "tv")
        y += bar_h + gap
    return svg(w, h, out, title)


def grouped_hbars(cats, series, title, vmax=100, w=760, label_w=250, bar_h=11, inner=2, gap=16, fmt=None, ticks=(0, 25, 50, 75, 100)):
    """cats: (label, sublabel, [values or None]); series: (name, cls). Legend on top."""
    fmt = fmt or (lambda v: f"{v:g}")
    px = label_w
    pw = w - label_w - 60
    out = ""
    lx = px
    for name, cls in series:
        out += f'<rect x="{lx}" y="4" width="12" height="12" rx="3" class="{cls}"/>'
        out += text(lx + 18, 14.5, name, "tl")
        lx += 30 + sum(7.2 if ord(ch) < 128 else 12.5 for ch in name)
    top = 48
    n = len(series)
    block = n * bar_h + (n - 1) * inner
    h = top + len(cats) * (block + gap) + 4
    for tv in ticks:
        tx = px + pw * tv / vmax
        out += f'<line x1="{tx}" y1="{top - 8}" x2="{tx}" y2="{h - 8}" class="{"axis" if tv == 0 else "grid"}"/>'
        out += text(tx, top - 13, fmt(tv), "tx", "middle")
    y = top
    for label, sub, vals in cats:
        out += text(px - 12, y + block / 2 - (3 if sub else -4), label, "t", "end")
        if sub:
            out += text(px - 12, y + block / 2 + 12, sub, "tx", "end")
        by = y
        for (name, cls), v in zip(series, vals):
            if v is None:
                out += text(px + 6, by + bar_h - 1.5, "–", "tx")
            else:
                bw = pw * v / vmax
                out += _bar(px, by, bw, bar_h, cls, f"{label} · {name}: {fmt(v)}")
                out += text(px + bw + 6, by + bar_h - 1.5, fmt(v), "tvs")
            by += bar_h + inner
        y += block + gap
    return svg(w, h, out, title)


def stacked(segs, title, total=None, w=760, bar_h=28, unit="GB", label=None, scale_max=None):
    """One tall segmented bar. segs: (name, value, cls, dark_text?)"""
    total = total or sum(s[1] for s in segs)
    scale_max = scale_max or total
    x0 = 0
    pw = w
    out = ""
    y = 8 if not label else 26
    if label:
        out += text(0, 14, label, "th")
    x = x0
    for i, seg in enumerate(segs):
        name, v, cls = seg[0], seg[1], seg[2]
        sw = pw * v / scale_max
        gapw = 2 if i < len(segs) - 1 else 0
        out += f'<rect x="{x:.1f}" y="{y}" width="{max(sw - gapw, 1):.1f}" height="{bar_h}" rx="4" class="{cls}"><title>{esc(name)}: {v:g} {unit}</title></rect>'
        lab = f"{v:g}"
        if sw > 12 + len(lab) * 7.5:
            tc = "ti-d" if (len(seg) > 3 and seg[3]) else "ti"
            out += text(x + 8, y + bar_h / 2 + 4.5, lab, tc)
        x += sw
    # legend
    ly = y + bar_h + 22
    lx = 0
    for seg in segs:
        name, v, cls = seg[0], seg[1], seg[2]
        item = f"{name} {v:g}{'' if unit == '%' else ' '}{unit}"
        wtxt = 26 + sum(12.5 if ord(c) > 0x2E80 else 6.9 for c in item)
        if lx + wtxt > w:
            lx = 0
            ly += 22
        out += f'<rect x="{lx}" y="{ly - 10.5}" width="12" height="12" rx="3" class="{cls}"/>'
        out += text(lx + 18, ly, item, "tl")
        lx += wtxt + 8
    return svg(w, ly + 10, out, title)


def columns(rows, title, vmax, w=360, h=230, fmt=None, ticks=(), unit="", cls="s1", ylabel=None):
    """Simple vertical bars for small-multiple panels. rows: (xlabel, value, value_label|None)."""
    fmt = fmt or (lambda v: f"{v:g}")
    left, right, top, bottom = 46, 12, 30, 34
    pw = w - left - right
    ph = h - top - bottom
    out = ""
    if ylabel:
        out += text(left - 38, 14, ylabel, "th")
    for tv in ticks:
        ty = top + ph - ph * tv / vmax
        out += f'<line x1="{left}" y1="{ty}" x2="{w - right}" y2="{ty}" class="{"axis" if tv == 0 else "grid"}"/>'
        out += text(left - 8, ty + 4, fmt(tv), "tx", "end")
    slot = pw / len(rows)
    bw = min(24, slot * 0.5)
    for i, row in enumerate(rows):
        xl, v = row[0], row[1]
        vl = row[2] if len(row) > 2 and row[2] else fmt(v)
        cx = left + slot * (i + 0.5)
        bh = ph * v / vmax
        x, y = cx - bw / 2, top + ph - bh
        r = 4 if bh > 5 else 0
        d = f"M{x} {top + ph}V{y + r}A{r} {r} 0 0 1 {x + r} {y}H{x + bw - r}A{r} {r} 0 0 1 {x + bw} {y + r}V{top + ph}Z"
        out += f'<path d="{d}" class="{cls}"><title>{esc(xl)}: {esc(vl)}{unit}</title></path>'
        out += text(cx, y - 6, vl, "tvs", "middle")
        out += text(cx, top + ph + 18, xl, "tx", "middle")
    return svg(w, h, out, title, "dg dg-s")


# ---------------------------------------------------------------- HTML helpers

def fig(n, inner, cap, wide=False, table=None):
    t = ""
    if table:
        t = f'<details class="tv"><summary>{L("표로 보기", "View as table")}</summary>{table}</details>'
    return (
        f'<figure class="fig{" wide" if wide else ""}" id="fig{n}"><div class="figbody">{inner}</div>{t}'
        f'<figcaption><b>{L("그림", "Fig.")} {n}.</b> {cap}</figcaption></figure>'
    )


def table(head, rows, cls="tbl", caption=None):
    out = f'<div class="tw"><table class="{cls}">'
    if caption:
        out += f"<caption>{caption}</caption>"
    out += "<thead><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
    for r in rows:
        out += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return out + "</tbody></table></div>"


def callout(kind, title, body):
    return f'<aside class="co co-{kind}"><div class="co-t">{title}</div><div class="co-b">{body}</div></aside>'


def h2(no, sid, title, lead=None):
    out = f'<h2 id="{sid}"><span class="no">{no}</span>{title}</h2>'
    if lead:
        out += f'<p class="lead">{lead}</p>'
    return out


CSS = """
:root{color-scheme:light;
--page:#f7f7f5;--surface:#ffffff;--ink:#191919;--ink2:#5f5f5f;--ink3:#8a8a8a;--line:#e4e4e0;--line2:#c8c8c4;
--s1:#257de0;--s2:#f47230;--s3:#00b894;--s4:#f2a600;--s7:#6a4ce2;--s8:#ec4647;--mute:#b9bec6;
--s1-t:#e8f1fd;--s2-t:#fdeee6;--s3-t:#e0f6f1;--s4-t:#fdf3d9;--s7-t:#eeeafc;--s8-t:#fdeaea;--n-t:#f1f1ee;
--s1-b:#9cc4f3;--s2-b:#f6b795;--s3-b:#86dccb;--s4-b:#f0cf7a;--s7-b:#b9aaf2;--s8-b:#f3a4a4;--n-b:#d2d2cd;
--good:#0aac23;--warn:#b97700;--crit:#dc3c3d;--link:#1b64be;--code:#f1f1ee}
@media (prefers-color-scheme:dark){:root{color-scheme:dark;
--page:#0d0d0d;--surface:#191919;--ink:#efefef;--ink2:#a6a6a6;--ink3:#7c7c7c;--line:#2e2e2e;--line2:#474747;
--s1:#338ced;--s2:#e76624;--s3:#00a888;--s4:#d28e05;--s7:#9887ef;--s8:#eb6263;--mute:#5a606b;
--s1-t:#13273f;--s2-t:#3a2114;--s3-t:#0d2f29;--s4-t:#33280d;--s7-t:#241f3f;--s8-t:#3a1a1a;--n-t:#232323;
--s1-b:#27548c;--s2-b:#87401d;--s3-b:#126a59;--s4-b:#7a5810;--s7-b:#4f448f;--s8-b:#8a3a3b;--n-b:#3d3d3d;
--good:#2fc44a;--warn:#e0a52a;--crit:#eb6263;--link:#6aabf1;--code:#242424}}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--page);color:var(--ink);font:16px/1.75 "Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Noto Sans KR","Segoe UI",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
a{color:var(--link);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:980px;margin:0 auto;padding:0 24px 80px}
header.hero{padding:56px 0 28px;border-bottom:1px solid var(--line)}
.kicker{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--s1);font-weight:600;display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.lang{margin-left:auto;font-size:13px;text-transform:none;letter-spacing:0;font-weight:500}
.lang a{border:1px solid var(--line2);border-radius:999px;padding:4px 12px;color:var(--ink2)}
.lang a:hover{border-color:var(--s1);color:var(--s1);text-decoration:none}
h1{font-size:clamp(28px,4.6vw,42px);line-height:1.22;margin:14px 0 12px;letter-spacing:-.02em;font-weight:700}
.sub{font-size:18px;color:var(--ink2);margin:0 0 18px;max-width:760px}
.meta{display:flex;flex-wrap:wrap;gap:8px;font-size:13px;color:var(--ink2)}
.chip{border:1px solid var(--line2);border-radius:999px;padding:3px 11px;background:var(--surface)}
h2{font-size:26px;line-height:1.3;margin:72px 0 10px;letter-spacing:-.015em;display:flex;gap:14px;align-items:baseline;scroll-margin-top:16px}
h2 .no{flex:none;font-size:14px;font-weight:700;color:var(--surface);background:var(--ink);border-radius:8px;min-width:30px;height:30px;display:inline-flex;align-items:center;justify-content:center;transform:translateY(-3px)}
h3{font-size:19px;margin:38px 0 8px;line-height:1.4}
h4{font-size:16px;margin:24px 0 6px}
p{margin:10px 0}
.lead{font-size:17.5px;color:var(--ink2);margin:0 0 18px}
ul,ol{padding-left:22px;margin:10px 0}li{margin:5px 0}
code,kbd{font:13.5px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;background:var(--code);border-radius:5px;padding:1px 5px}
pre{background:var(--code);border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow:auto;font:13px/1.6 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;margin:14px 0}
pre code{background:none;padding:0;font:inherit}
.tldr{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:26px 0 8px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.card .n{font-size:12.5px;font-weight:700;color:var(--s1);letter-spacing:.05em}
.card h3{margin:4px 0 6px;font-size:18px}
.card p{margin:0;color:var(--ink2);font-size:15px;line-height:1.65}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:22px 0}
.kpi{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.kpi b{display:block;font-size:26px;line-height:1.2;letter-spacing:-.02em;font-weight:700}
.kpi span{display:block;font-size:13px;color:var(--ink2);line-height:1.45;margin-top:4px}
.toc{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:16px 22px;margin:30px 0 0;font-size:15px}
.toc b{font-size:13px;letter-spacing:.05em;color:var(--ink3);text-transform:uppercase}
.toc ol{columns:2;column-gap:40px;margin:8px 0 0;padding-left:20px}.toc li{margin:3px 0;break-inside:avoid}
.fig{margin:26px 0;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:20px 20px 14px}
.figbody{overflow-x:auto}
.fig svg.dg{display:block;width:100%;height:auto;min-width:640px}
.fig svg.dg-s{min-width:0}
.fig img{display:block;max-width:100%;height:auto;border-radius:8px}
.panels{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
.shots{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.shots figure{margin:0}.shots figcaption{font-size:13px;color:var(--ink2);margin-top:6px;border:0;padding:0}
figcaption{font-size:14px;color:var(--ink2);margin-top:12px;border-top:1px solid var(--line);padding-top:10px;line-height:1.6}
figcaption b{color:var(--ink)}
details.tv{margin-top:10px;font-size:13.5px}details.tv summary{cursor:pointer;color:var(--ink2)}
.tw{overflow-x:auto;margin:16px 0}
table.tbl{border-collapse:collapse;width:100%;font-size:14.5px;line-height:1.6;background:var(--surface);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.tbl caption{caption-side:top;text-align:left;font-size:13.5px;color:var(--ink2);padding:0 2px 8px}
.tbl th{text-align:left;font-size:13px;color:var(--ink2);font-weight:600;background:var(--n-t);padding:9px 12px;border-bottom:1px solid var(--line);white-space:nowrap}
.tbl td{padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.tbl tr:last-child td{border-bottom:0}
.tbl td.num,.tbl th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.tbl .dim{color:var(--ink2);font-size:13.5px}
.co{border-radius:12px;padding:14px 18px;margin:20px 0;border:1px solid var(--line);background:var(--surface);border-left:4px solid var(--s1)}
.co-t{font-weight:700;margin-bottom:2px}.co-b{color:var(--ink);font-size:15.5px}.co-b p{margin:6px 0}
.co-key{border-left-color:var(--s1);background:var(--s1-t);border-color:var(--s1-b)}
.co-warn{border-left-color:var(--s4);background:var(--s4-t);border-color:var(--s4-b)}
.co-hy{border-left-color:var(--s2);background:var(--s2-t);border-color:var(--s2-b)}
.co-note{border-left-color:var(--line2);background:var(--n-t)}
.two{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin:16px 0}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:16px 0}
.mini{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-size:15px}
.mini h4{margin:0 0 6px;font-size:15.5px}.mini ul{margin:4px 0 0;padding-left:18px}.mini li{margin:3px 0}
.mini.good{border-top:3px solid var(--s3)}.mini.cond{border-top:3px solid var(--s4)}.mini.no{border-top:3px solid var(--s8)}
.badge{display:inline-block;font-size:12.5px;font-weight:600;border-radius:999px;padding:1px 9px;white-space:nowrap;border:1px solid}
.bg-g{color:var(--good);border-color:var(--s3-b);background:var(--s3-t)}
.bg-y{color:var(--warn);border-color:var(--s4-b);background:var(--s4-t)}
.bg-r{color:var(--crit);border-color:var(--s8-b);background:var(--s8-t)}
.bg-b{color:var(--link);border-color:var(--s1-b);background:var(--s1-t)}
blockquote{margin:16px 0;padding:10px 18px;border-left:3px solid var(--line2);color:var(--ink2);font-size:15.5px}
blockquote cite{display:block;font-size:13px;font-style:normal;color:var(--ink3);margin-top:4px}
.src{font-size:13px;color:var(--ink3)}
footer{margin-top:70px;border-top:1px solid var(--line);padding-top:18px;font-size:13.5px;color:var(--ink2)}
/* svg tokens */
svg text{font-family:inherit}
.t{font-size:13px;fill:var(--ink)}.th{font-size:13.5px;font-weight:650;fill:var(--ink)}
.ts{font-size:11.8px;fill:var(--ink2)}.tl{font-size:12px;fill:var(--ink2)}.tx{font-size:11.5px;fill:var(--ink3);font-variant-numeric:tabular-nums}
.tv{font-size:13px;font-weight:650;fill:var(--ink);font-variant-numeric:tabular-nums}.tvs{font-size:11.5px;font-weight:600;fill:var(--ink);font-variant-numeric:tabular-nums}
.tp{font-size:11.5px;font-weight:600;fill:var(--ink2)}.ti{font-size:12.5px;font-weight:650;fill:#fff}.ti-d{font-size:12.5px;font-weight:650;fill:#0b0b0b}
.tbig{font-size:22px;font-weight:700;fill:var(--ink)}
.grid{stroke:var(--line);stroke-width:1}.axis{stroke:var(--line2);stroke-width:1}
.s1{fill:var(--s1)}.s2{fill:var(--s2)}.s3{fill:var(--s3)}.s4{fill:var(--s4)}.s7{fill:var(--s7)}.s8{fill:var(--s8)}.sm{fill:var(--mute)}
.b0{fill:var(--n-t);stroke:var(--n-b);stroke-width:1.2}
.b1{fill:var(--s1-t);stroke:var(--s1-b);stroke-width:1.2}
.b2{fill:var(--s2-t);stroke:var(--s2-b);stroke-width:1.2}
.b3{fill:var(--s3-t);stroke:var(--s3-b);stroke-width:1.2}
.b4{fill:var(--s4-t);stroke:var(--s4-b);stroke-width:1.2}
.b7{fill:var(--s7-t);stroke:var(--s7-b);stroke-width:1.2}
.b8{fill:var(--s8-t);stroke:var(--s8-b);stroke-width:1.2}
.bs{fill:var(--surface);stroke:var(--line2);stroke-width:1.2}
.zone{fill:none;stroke:var(--line2);stroke-width:1.2;stroke-dasharray:6 5}
.pl{fill:var(--surface);stroke:var(--line2);stroke-width:1}
.ar{stroke-width:1.6;fill:none}
.ar-n{stroke:var(--ink3)}.ar-b{stroke:var(--s1)}.ar-o{stroke:var(--s2)}.ar-r{stroke:var(--s8)}.ar-g{stroke:var(--s3)}
.mk-n{fill:var(--ink3)}.mk-b{fill:var(--s1)}.mk-o{fill:var(--s2)}.mk-r{fill:var(--s8)}.mk-g{fill:var(--s3)}
.ln1{stroke:var(--s1);stroke-width:2;fill:none;stroke-linejoin:round;stroke-linecap:round}
.ln2{stroke:var(--s2);stroke-width:2;fill:none;stroke-linejoin:round;stroke-linecap:round}
.dot1{fill:var(--s1);stroke:var(--surface);stroke-width:2}.dot2{fill:var(--s2);stroke:var(--surface);stroke-width:2}
@media (max-width:760px){.tldr,.two,.three,.panels,.shots{grid-template-columns:1fr}.kpis{grid-template-columns:repeat(2,1fr)}.toc ol{columns:1}h2{font-size:22px;margin-top:56px}.wrap{padding:0 16px 60px}}
@media print{body{background:#fff}.fig,.card,.kpi,.co,table.tbl{break-inside:avoid}.lang{display:none}}
"""


def page(lang, title, desc, body, other_href):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="article">
<link rel="alternate" hreflang="{'en' if lang == 'ko' else 'ko'}" href="{other_href}">
<style>{CSS}</style>
</head>
<body>
{MARKERS}
<div class="wrap">
{body}
</div>
</body>
</html>
"""
