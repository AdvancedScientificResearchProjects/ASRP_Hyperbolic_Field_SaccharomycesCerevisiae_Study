#!/usr/bin/env python3
"""Phone (portrait, 480 units wide) variants of every generated showcase figure.

    python3 tools/build_visuals.py        # writes the desktop figures and, at the end, these phone twins

For every desktop figure NAME.{en,ru}.svg written by tools/build_visuals.py this module writes
NAME-mobile.{en,ru}.svg next to it. The twins are drawn, not scaled: the same title, description, labels,
numbers and state words as the desktop figure (all taken from the dictionaries and the facts in
build_visuals.py, nothing is re-typed here), re-flowed into one column for a narrow screen. Pages offer them
through <picture><source media="(max-width: 600px)"> (tools/mobile_pictures.py).

Rules on top of the ASRP visual standard of svgkit.py: width 480 units; no text below 15 units, which is
12.2 px when a phone shows the figure 390 px wide; static (no <animate>); text never sits on a solid
coloured fill (chips are outlined), so the contrast check of the Agents Hierarchy instrument can read it.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_visuals as bv  # noqa: E402
from svgkit import (Canvas, svg_open, text, text_width, wrap, write, INK, MUTED, TEAL, VIOLET, GOLD,  # noqa: E402
                    GREEN, AMBER, BLUE, PANEL, LINE, BG0, RADIUS)

W = 480
PAD = 20
INNER = W - 2 * PAD
FS = 15          # smallest size on a phone twin
FS_BODY = 16
FS_TITLE = 23
LH = 21          # line height of FS text


class Phone(Canvas):
    """A portrait canvas whose height is known only at the end: `save` writes the real height."""

    def __init__(self, title, desc):
        self.title, self.desc = title, desc
        Canvas.__init__(self, W, 100, title, desc)

    def finish(self, h):
        self.h = h
        self.o[0] = svg_open(W, h, self.title, self.desc)
        return "\n".join([drawn_glyphs(f) for f in self.o] + ["</svg>\n"])

    def lines(self, x, y, s, size=FS, color=MUTED, weight=400, width=INNER, lh=None, anchor="start"):
        """Wrapped text; y is the baseline of the first line; returns the y below the block."""
        lh = lh or round(size * 1.38)
        for ln in wrap(s, size, width, weight >= 600):
            self.o.append(text(x, y, ln, size, color, anchor, weight, 0, width))
            y += lh
        return y

    def header(self, title, sub, tag):
        y = 34
        y = self.lines(PAD, y, tag, FS, TEAL, 700, lh=20)
        y += 10
        y = self.lines(PAD, y, title, FS_TITLE, INK, 700, lh=29)
        if sub:
            y = self.lines(PAD, y, sub, FS, MUTED, 400, lh=LH)
        return y + 4

    def card(self, x, y, w, title, body=(), status=(), stroke=TEAL, h=None, center=False, title_size=FS_BODY, valign="top"):
        return self.box(x, y, w, title, body, status=status, stroke=stroke, h=h, title_size=title_size, pad=14,
                        center=center, valign=valign, body_size=FS, status_size=FS)

    def need(self, w, title, body=(), status=(), title_size=FS_BODY):
        """Height a card of width w needs (measured with a throwaway canvas)."""
        probe = Phone("", "")
        return probe.card(0, 0, w, title, body, status, title_size=title_size)[3]

    def section(self, y, label, color=TEAL):
        self.o.append(text(PAD, y, label, FS, color, "start", 800, 0.6, INNER))
        return y + 14

    def foot(self, y, parts, color=MUTED):
        for p in ([parts] if isinstance(parts, str) else parts):
            y = self.lines(PAD, y, p, FS, color, 400, lh=LH)
        return y

    def down(self, x, y0, y1, color=TEAL, dashed=False):
        self.arrow([(x, y0), (x, y1)], color, dashed=dashed, animate=False)


# The state shapes (and the arrow inside one plan label) are drawn as geometry on the phone twins: the word stays
# text, the shape no longer depends on the reader's font having the symbol.
GLYPHS = "■◧◇✕→"
TEXT_RE = re.compile(r"<text x='([-0-9.]+)' y='([-0-9.]+)' (font-family=\"[^\"]*\" font-size='([0-9.]+)' fill='([^']+)' "
                     r"text-anchor='(\w+)' font-weight='(\d+)'[^>]*)>([^<]*)</text>")


def shape(ch, x, base, size, col):
    """SVG for one state shape whose left edge is x, sitting on the text baseline."""
    s = size * 0.62
    top = base - s - size * 0.08
    if ch == "■":
        return "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s'/>" % (x, top, s, s, col)
    if ch == "◧":
        return ("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='none' stroke='%s' stroke-width='1.4'/>"
                "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' fill='%s'/>" % (x, top, s, s, col, x, top, s / 2, s, col))
    if ch == "◇":
        cx, cy = x + s / 2 + 1, top + s / 2
        r = s / 2 + 1
        return ("<polygon points='%.1f,%.1f %.1f,%.1f %.1f,%.1f %.1f,%.1f' fill='none' stroke='%s' stroke-width='1.5'/>"
                % (cx, cy - r, cx + r, cy, cx, cy + r, cx - r, cy, col))
    if ch == "✕":
        return ("<path d='M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f' stroke='%s' stroke-width='2.2' stroke-linecap='round'/>"
                % (x, top, x + s, top + s, x + s, top, x, top + s, col))
    cy = top + s / 2  # →
    return ("<path d='M%.1f,%.1f L%.1f,%.1f M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='1.6' "
            "stroke-linecap='round' stroke-linejoin='round'/>" % (x + 1, cy, x + s + 3, cy, x + s - 1, cy - 4, x + s + 3, cy, x + s - 1, cy + 4, col))


def drawn_glyphs(fragment):
    """Rewrite every <text> in the fragment that holds a state shape: text pieces plus drawn shapes."""
    def one(m):
        x, y, attrs, size, col, anchor, weight, content = m.groups()
        if not any(g in content for g in GLYPHS):
            return m.group(0)
        x, y, size, bold = float(x), float(y), float(size), int(weight) >= 600
        content = content.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        parts = re.split("([%s])" % GLYPHS, content)
        def slot(p):
            return size * (1.35 if p == "→" else 0.95)

        def adv(p):  # text_width over-estimates on purpose; 0.92 keeps a drawn arrow close to its neighbours
            return text_width(p, size, bold) * 0.92
        total = sum(slot(p) if p in GLYPHS else adv(p) for p in parts if p)
        cx = x - (total / 2 if anchor == "middle" else total if anchor == "end" else 0)
        out = []
        for p in parts:
            if not p:
                continue
            if p in GLYPHS:
                out.append(shape(p, cx + size * (0.2 if p == "→" else 0.1), y, size, col))
                cx += slot(p)
            else:
                if p.strip():
                    out.append(text("%.1f" % cx, "%.1f" % y, p.strip() if p.startswith(" ") else p.rstrip(), size, col,
                                    "start", int(weight)) if not p.startswith(" ") else
                               text("%.1f" % (cx + adv(" ")), "%.1f" % y, p.strip(), size, col, "start", int(weight)))
                cx += adv(p)
        return "".join(out)
    return TEXT_RE.sub(one, fragment)


def bars(cv, x, y, w, h, series, vmax, unit_fmt):
    """Vertical bars as on the desktop figure, sized for the phone column. Baseline at y + h."""
    n = len(series)
    gap = 16
    bw = (w - gap * (n - 1)) / n
    cv.o.append("<line x1='%s' y1='%s' x2='%s' y2='%s' stroke='%s' stroke-width='1.5'/>" % (x - 6, y + h, x + w + 6, y + h, LINE))
    for i, (lab, val, col) in enumerate(series):
        bh = max(2.0, h * val / vmax)
        bx = x + i * (bw + gap)
        cv.o.append("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='6' fill='%s' fill-opacity='0.85'/>" % (bx, y + h - bh, bw, bh, col))
        cv.o.append(text("%.1f" % (bx + bw / 2), "%.1f" % (y + h - bh - 8), unit_fmt(val), FS_BODY, INK, "middle", 700, 0, bw + gap))
        cv.o.append(text("%.1f" % (bx + bw / 2), y + h + 22, lab, FS, MUTED, "middle", 600, 0, bw + gap))
    return y + h + 22


def series_counts():
    F, C = bv.F, bv.CH_COLORS
    return [("CH0", int(F["mean_ch0"]), C["0"]), ("CH17", int(F["mean_ch17"]), C["17"]),
            ("CH19", int(F["mean_ch19"]), C["19"]), ("CH21", int(F["mean_ch21"]), C["21"])]


# --- hero banner -------------------------------------------------------------------------------
def banner(lang):
    c = bv.BANNER[lang]
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    y = cv.lines(PAD, 32, c["tag"], FS, MUTED, 700, lh=20)
    y += 12
    y = cv.lines(PAD, y, c["kicker"], FS, TEAL, 700, lh=20)
    size = 30 if lang == "en" else 27
    y += size - 8
    y = cv.lines(PAD, y, c["title"], size, INK, 800, lh=size + 6)
    y = cv.lines(PAD, y, " ".join(c["sub"]), 18, MUTED, 400, lh=24)
    y += 14
    y = cv.lines(PAD, y, c["chart"], FS, TEAL, 700, lh=20)
    y = bars(cv, PAD + 16, y + 20, INNER - 32, 150, series_counts(), 215, lambda v: str(v))
    y += 22
    # chips: one per line, outlined (no solid coloured fill behind text)
    for i, chip in enumerate(c["chips"]):
        chip = bv.fmt(chip)
        w = text_width(chip, FS, True) + 32
        col = [GOLD, TEAL, GREEN][i]
        cv.o.append("<rect x='%d' y='%d' width='%.1f' height='34' rx='17' fill='%s' stroke='%s' stroke-width='1.4'/>" % (PAD, y, w, PANEL, col))
        cv.o.append(text("%.1f" % (PAD + w / 2), y + 22, chip, FS, INK, "middle", 700, 0, w))
        y += 44
    y += 10
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- programme map -----------------------------------------------------------------------------
def programme(lang):
    c = bv.PROG[lang]
    st = bv.STATE[lang]
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    for t, body, state, col in c["cards"]:
        _, _, _, h = cv.card(PAD, y, INNER, t, [bv.fmt(b) for b in body], status=[st[state]], stroke=col)
        y += h + 12
    t, body = c["design"]
    _, _, _, h = cv.card(PAD, y, INNER, t, [bv.fmt(b) for b in body], stroke=BLUE)
    y += h + 26
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- density results ---------------------------------------------------------------------------
def results(lang):
    c = bv.RES[lang]
    F = bv.F
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    right = [("CH0", float(F["occ1_ch0"]), bv.CH_COLORS["0"]), ("CH17", float(F["occ1_ch17"]), bv.CH_COLORS["17"]),
             ("CH19", float(F["occ1_ch19"]), bv.CH_COLORS["19"]), ("CH21", float(F["occ1_ch21"]), bv.CH_COLORS["21"])]
    for label, series, vmax, unit, notes in ((c["left"], series_counts(), 215, lambda v: str(v), c["lnote"]),
                                             (c["right"], right, 0.27, lambda v: "%.3f" % v, c["rnote"])):
        top = y
        probe = len(cv.o)  # the panel rect is inserted here once its height is known
        yy = cv.lines(PAD + 16, top + 30, label, FS, BLUE, 800, INNER - 32, lh=20)
        yy = bars(cv, PAD + 34, yy + 26, INNER - 68, 150, series, vmax, unit) + 26
        for i, ln in enumerate(notes):
            first = notes is c["lnote"] and i == 0
            yy = cv.lines(PAD + 16, yy, bv.fmt(ln), FS, INK if first else MUTED, 600 if first else 400, INNER - 32, lh=LH)
        bottom = yy - 6
        cv.o.insert(probe, "<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>"
                    % (PAD, top, INNER, bottom - top, RADIUS + 2, PANEL, BLUE))
        y = bottom + 14
    y += 12
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- claimed vs shown --------------------------------------------------------------------------
def claimed(lang):
    c = bv.CLAIM[lang]
    st = bv.STATE[lang]
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    # the desktop subtitle reads "left: claim, right: shown"; stacked cards name both parts instead
    y = cv.header(c["title"], "", c["tag"]) + 8
    cols = c["cols"]
    for topic, claim, shown, state in c["rows"]:
        label, col = st[state]
        top = y
        probe = len(cv.o)
        yy = top + 26
        yy = cv.lines(PAD + 14, yy, topic, FS_BODY, INK, 700, INNER - 28, lh=21)
        yy += 4
        yy = cv.lines(PAD + 14, yy, cols[1], FS, BLUE, 700, INNER - 28, lh=20)
        yy = cv.lines(PAD + 14, yy, bv.fmt(claim), FS, MUTED, 400, INNER - 28, lh=LH)
        yy += 4
        yy = cv.lines(PAD + 14, yy, cols[2], FS, col, 700, INNER - 28, lh=20)
        yy = cv.lines(PAD + 14, yy, bv.fmt(shown), FS, MUTED, 400, INNER - 28, lh=LH)
        yy += 4
        yy = cv.lines(PAD + 14, yy, cols[3] + ": " + label, FS, col, 800, INNER - 28, lh=LH)
        bottom = yy - 6
        cv.o.insert(probe, "<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s' stroke-width='1.6'/>"
                    % (PAD, top, INNER, bottom - top, RADIUS, PANEL, col))
        y = bottom + 12
    y += 14
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- analysis flow -----------------------------------------------------------------------------
def flow(lang):
    c = bv.FLOW[lang]
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    cx = W / 2
    for i, (t, body, col) in enumerate(c["cards"]):
        _, _, _, h = cv.card(PAD, y, INNER, t, [bv.fmt(b) for b in body], stroke=col)
        y += h
        if i < 2:
            cv.down(cx, y + 3, y + 29, GOLD)
            y += 32
    # the photo set fans out to three methods: a trunk on the left, a branch into each card
    trunk_x = PAD + 8
    y_trunk0 = y + 3
    y += 30
    ix = PAD + 30
    rx = W - PAD - 10          # collector line on the right, outside the method cards
    mids = []
    for t, body, col in c["methods"]:
        _, _, _, h = cv.card(ix, y, rx - 16 - ix, t, [bv.fmt(b) for b in body], stroke=col)
        mids.append(y + h / 2)
        y += h + 14
    cv.o.append("<path d='M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>"
                % (cx, y_trunk0, cx, y_trunk0 + 14, trunk_x, y_trunk0 + 14, TEAL))
    cv.o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (trunk_x, y_trunk0 + 14, trunk_x, mids[-1], TEAL))
    for m in mids:
        cv.arrow([(trunk_x, m), (ix - 3, m)], TEAL, animate=False)
    # the three methods join at aggregation
    y -= 14
    t, body = c["join"]
    yj = y + 32
    for m in mids:
        cv.o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (rx - 14, m, rx, m, BLUE))
    cv.o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (rx, mids[0], rx, y + 14, BLUE))
    cv.arrow([(rx, y + 14), (cx, y + 14), (cx, yj - 3)], BLUE, animate=False)
    _, _, _, h = cv.card(PAD, yj, INNER, t, [bv.fmt(b) for b in body], stroke=BLUE)
    y = yj + h
    cv.down(cx, y + 3, y + 27, GREEN)
    t, body = c["out"]
    _, _, _, h = cv.card(PAD, y + 30, INNER, t, [bv.fmt(b) for b in body], stroke=GREEN)
    y += 30 + h + 26
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- timeline ----------------------------------------------------------------------------------
def timeline(lang):
    bv.check_dates()
    c = bv.TL[lang]
    desc = c["desc"].format(plan="; ".join("%s %s" % (d, t[lang]) for d, t in bv.TIMELINE_PLAN),
                            rec="; ".join("%s %s" % (d, bv.fmt(t[lang])) for d, t, _, _ in bv.TIMELINE_REC))
    cv = Phone(c["title"], desc)
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    lx = PAD + 8
    bx = PAD + 28
    for events, col, lab in ((bv.TIMELINE_PLAN, GOLD, c["lanes"][0]), (bv.TIMELINE_REC, TEAL, c["lanes"][1])):
        y = cv.lines(PAD, y + 10, lab, FS, col, 800, lh=20)
        y += 2
        y0 = y
        dots = []
        for ev in events:
            date, t = ev[0], ev[1]
            x, yy, w, h = cv.card(bx, y, W - PAD - bx, date, [bv.fmt(t[lang])], stroke=col, title_size=FS)
            dots.append(y + 22)
            if events is bv.TIMELINE_REC and ev[2] is None:
                cv.o.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' rx='%d' fill='none' stroke='%s' stroke-width='4'/>" % (x, y, w, h, RADIUS, BG0))
                cv.o.append("<rect x='%.1f' y='%d' width='%.1f' height='%d' rx='%d' fill='none' stroke='%s' stroke-width='2' stroke-dasharray='6 5'/>" % (x, y, w, h, RADIUS, col))
            y += h + 8
        cv.o.append("<line x1='%d' y1='%d' x2='%d' y2='%d' stroke='%s' stroke-width='2' stroke-opacity='0.6'/>" % (lx, y0 + 8, lx, dots[-1], col))
        for d in dots:
            cv.o.append("<circle cx='%d' cy='%d' r='6' fill='%s'/>" % (lx, d, col))
        y += 8
    y += 14
    y = cv.foot(y, c["note"])
    return cv.finish(y + 6)


# --- ecosystem flow ----------------------------------------------------------------------------
def ecosystem(lang):
    c = bv.ECO[lang]
    st = bv.STATE[lang]
    cv = Phone(c["title"], bv.fmt(c["desc"]))
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    gap = 12
    hw = (INNER - gap) / 2
    xs = [PAD, PAD + hw + gap]

    def pair(items, y):
        h = max(cv.need(hw, t, [bv.fmt(b) for b in body]) for t, body, _ in items)
        for x, (t, body, col) in zip(xs, items):
            cv.card(x, y, hw, t, [bv.fmt(b) for b in body], stroke=col, h=h)
        return h

    h = pair(c["left"], y)
    top_bottom = y + h
    yc = top_bottom + 44
    t, body, state = c["centre"]
    _, _, _, hc = cv.card(PAD + 40, yc, INNER - 80, t, [bv.fmt(b) for b in body], status=[st[state]], stroke=GOLD)
    for x, (_, _, col) in zip(xs, c["left"]):
        cv.arrow([(x + hw / 2, top_bottom + 3), (x + hw / 2, yc - 3)], col, animate=False)
    yb = yc + hc + 44
    h = pair(c["right"], yb)
    # the patent application feeds the study; the sibling studies are only listed (dashed, outward)
    cv.arrow([(xs[0] + hw / 2, yb - 3), (xs[0] + hw / 2, yc + hc + 3)], c["right"][0][2], animate=False)
    cv.arrow([(xs[1] + hw / 2, yc + hc + 3), (xs[1] + hw / 2, yb - 3)], c["right"][1][2], dashed=True, animate=False)
    y = yb + h + 26
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


# --- redraws of the earlier mermaid diagrams ---------------------------------------------------
def groups(lang):
    c = bv.GROUPS[lang]
    cv = Phone(c["title"], c["desc"])
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    gap = 12
    pw = INNER - 22  # room on the right for the line that collects both panels
    top = y
    cv.o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>" % (PAD, top, pw, 10, RADIUS + 2, PANEL, LINE))
    panel_i = len(cv.o) - 1
    yy = cv.lines(PAD + 16, top + 28, c["t_panel"], FS, MUTED, 800, pw - 32, lh=20)
    bw = (pw - 32 - gap) / 2
    for i, (t, col) in enumerate(c["groups"]):
        x = PAD + 16 + (i % 2) * (bw + gap)
        cv.card(x, yy + (i // 2) * (76 + gap), bw, t, [c["n"]], stroke=col, h=76, center=True)
    bottom = yy + 2 * 76 + gap + 16
    cv.o[panel_i] = "<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>" % (PAD, top, pw, bottom - top, RADIUS + 2, PANEL, LINE)
    y = bottom + 14
    top2 = y
    cv.o.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>" % (PAD, top2, pw, 10, RADIUS + 2, PANEL, LINE))
    panel_j = len(cv.o) - 1
    yy = cv.lines(PAD + 16, top2 + 28, c["c_panel"], FS, MUTED, 800, pw - 32, lh=20)
    cv.card(PAD + 16, yy, pw - 32, c["control"], [c["n"]], stroke=MUTED, h=76, center=True)
    bottom2 = yy + 76 + 16
    cv.o[panel_j] = "<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s' stroke='%s'/>" % (PAD, top2, pw, bottom2 - top2, RADIUS + 2, PANEL, LINE)
    # both panels feed the measurements: a collector on the right edge
    mw = 300
    mx = (W - mw) / 2
    ym = bottom2 + 44
    rx = PAD + pw + 4  # collector at rx + 8
    cv.o.append("<path d='M%d,%.1f L%.1f,%.1f L%.1f,%.1f' fill='none' stroke='%s' stroke-width='2'/>"
                % (PAD + pw, (top + bottom) / 2, rx + 8, (top + bottom) / 2, rx + 8, bottom2 + 22, TEAL))
    cv.o.append("<line x1='%d' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (PAD + pw, (top2 + bottom2) / 2, rx + 8, (top2 + bottom2) / 2, TEAL))
    cv.arrow([(rx + 8, bottom2 + 22), (W / 2, bottom2 + 22), (W / 2, ym - 3)], TEAL, animate=False)
    cv.card(mx, ym, mw, c["meas"], [], stroke=TEAL, h=56, center=True)
    cv.down(W / 2, ym + 59, ym + 89)
    cv.card(mx, ym + 92, mw, c["res"], [], stroke=GREEN, h=56, center=True)
    y = ym + 92 + 56 + 30
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


def pipeline(lang):
    c = bv.PIPE[lang]
    st = bv.DECL[lang]
    cv = Phone(c["title"], c["desc"])
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    cx = W / 2
    gap = 12
    hw = (INNER - gap) / 2
    xs = [PAD, PAD + hw + gap]

    def one(key, y, stroke=TEAL, planned=True, w=300):
        t, body = c[key]
        _, _, _, h = cv.card((W - w) / 2, y, w, t, body, status=[st] if planned else [], stroke=stroke, center=True)
        return y + h

    y = one("phone", y, MUTED, False)
    cv.down(cx, y + 3, y + 25)
    y = one("cp", y + 28)
    cv.down(cx, y + 3, y + 25)
    # decision diamond
    dy, dh, dw = y + 28 + 52, 52, 110
    cv.add("<polygon points='%d,%d %d,%d %d,%d %d,%d' fill='%s' stroke='%s' stroke-width='1.6'/>"
           % (cx, dy - dh, cx + dw, dy, cx, dy + dh, cx - dw, dy, PANEL, GOLD))
    for i, ln in enumerate(c["dec"]):
        cv.label(cx, dy + 5 + (i - (len(c["dec"]) - 1) / 2) * 19, ln, FS, INK, "middle", 700, box=2 * dw - 60)
    y = dy + dh
    yb = y + 44
    for x in xs:
        cv.arrow([(cx, y + 2), (cx, y + 12), (x + hw / 2, y + 12), (x + hw / 2, yb - 3)], GOLD, animate=False)
    bottoms = []
    for x, branch, keys in ((xs[0], c["b1"], ("ys", "mo")), (xs[1], c["b2"], ("cv", "ci"))):
        yy = cv.lines(x + 4, yb + 16, branch.upper(), FS, GOLD, 800, hw - 8, lh=20) + 2
        for k, key in enumerate(keys):
            t, body = c[key]
            h = max(cv.need(hw, c[kk][0], c[kk][1], [st]) for kk in ("ys", "mo", "cv", "ci"))
            cv.card(x, yy, hw, t, body, status=[st], stroke=TEAL, h=h, center=True)
            if k == 0:
                cv.down(x + hw / 2, yy + h + 3, yy + h + 25)
                yy += h + 28
            else:
                yy += h
        bottoms.append(yy)
    y = max(bottoms)
    ya = y + 44
    for x in xs:
        cv.arrow([(x + hw / 2, y + 3), (x + hw / 2, y + 22), (cx, y + 22), (cx, ya - 3)], TEAL, animate=False)
    y = one("am", ya)
    cv.down(cx, y + 3, y + 25)
    y = one("lme", y + 28)
    cv.down(cx, y + 3, y + 25)
    y = one("res", y + 28, GREEN, False)
    y += 30
    y = cv.foot(y, c["foot"])
    return cv.finish(y + 6)


def plan(lang):
    c = bv.PLAN[lang]
    st_d = bv.DECL[lang]
    st_p = bv.STATE[lang]["planned"]
    cv = Phone(c["title"], c["desc"])
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    cx = W / 2
    gap = 12
    hw = (INNER - gap) / 2
    def body(t):  # an arrow inside a label starts its own line, so the drawn arrow never needs a measured gap
        a, sep, b = t.partition("→")
        return [a.strip(), "→" + b.strip()] if sep else [t]
    h = max(cv.need(hw, d, body(t), [st_d if i < 5 else st_p]) for i, (d, t) in enumerate(c["steps"]))
    # two columns, read row by row (1 2 / 3 4 / ...), arrows follow the order
    pos = []
    for i, (d, t) in enumerate(c["steps"]):
        x = PAD + (i % 2) * (hw + gap)
        yy = y + (i // 2) * (h + 34)
        cv.card(x, yy, hw, d, body(t), status=[st_d if i < 5 else st_p], stroke=VIOLET if i < 5 else AMBER, h=h)
        pos.append((x, yy))
    for i in range(7):
        (x, yy), (x2, y2) = pos[i], pos[i + 1]
        if i % 2 == 0:
            cv.arrow([(x + hw + 1, yy + h / 2), (x2 - 2, y2 + h / 2)], TEAL, animate=False)
        else:
            cv.arrow([(x + hw / 2, yy + h + 3), (x + hw / 2, yy + h + 17), (x2 + hw / 2, yy + h + 17), (x2 + hw / 2, y2 - 3)], TEAL, animate=False)
    y = pos[-1][1] + h + 26
    y = cv.foot(y, [c["foot"]])
    return cv.finish(y + 6)


def patent(lang):
    c = bv.PAT[lang]
    st = bv.STATE[lang]["app"]
    cv = Phone(c["title"], c["desc"])
    y = cv.header(c["title"], c["sub"], c["tag"]) + 8
    cx = W / 2
    t, body = c["app"]
    _, _, _, h = cv.card(PAD + 20, y, INNER - 40, t, body, status=[st], stroke=GOLD, center=True)
    y += h
    cv.down(cx, y + 3, y + 27, GOLD)
    t, body = c["tech"]
    _, _, _, h = cv.card(PAD + 20, y + 30, INNER - 40, t, body, stroke=BLUE, center=True)
    y += 30 + h
    gap = 12
    hw = (INNER - gap) / 2
    hk = max(cv.need(hw, t, body) for t, body, _ in c["kids"])
    yk = y + 44
    yk2 = yk + hk + 34
    cv.o.append("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'/>" % (cx, y + 3, cx, yk2 - 14, BLUE))
    for i, (t, body, col) in enumerate(c["kids"]):
        x = PAD + (i % 2) * (hw + gap)
        yy = yk if i < 2 else yk2
        cv.card(x, yy, hw, t, body, stroke=col, h=hk, center=True, valign="middle")
        by = yy - 24 if i < 2 else yy - 14
        cv.arrow([(cx, by), (x + hw / 2, by), (x + hw / 2, yy - 3)], BLUE, animate=False)
    y = yk + 2 * hk + 34 + 26
    y = cv.foot(y, [c["foot"]])
    return cv.finish(y + 6)


FIGURES = [
    ("guide/assets/banner/hero-banner", banner), ("guide/assets/diagrams/programme-map", programme),
    ("guide/assets/diagrams/density-results", results), ("guide/assets/diagrams/claimed-vs-shown", claimed),
    ("guide/assets/diagrams/analysis-flow", flow), ("guide/assets/diagrams/timeline", timeline),
    ("guide/assets/diagrams/ecosystem-flow", ecosystem), ("guide/assets/diagrams/design-groups", groups),
    ("guide/assets/diagrams/planned-pipeline", pipeline), ("guide/assets/diagrams/plan-milestones", plan),
    ("guide/assets/diagrams/patent-connection", patent),
]


def main():
    for lang in ("en", "ru"):
        for stem, fn in FIGURES:
            write("%s-mobile.%s.svg" % (stem, lang), fn(lang))


if __name__ == "__main__":
    main()
