"""Draws the Weeto help illustrations as SVG, in the settled style (weeto-ui, docs/beeldstijl.md).

Every picture: an object left, a straight line with the small Weeto ring in the
middle, an object right. One drawing, five crops: kop (3:1), kaart (5:2), leeg (1:1), stap (5:2),
which is kaart on the colour of a card, for on a soft ground, and klein (31:14),
for a small picture beside a title on a card.
Light and dark come from the same file (prefers-color-scheme).
"""

import math
import pathlib

OUT = pathlib.Path(__file__).resolve().parents[2] / "dist" / "illustraties"
W = 4  # thin edge
STYLE = """<style>
.bg{fill:#F2F7F7}.paper{fill:#FFFFFF}.edge{stroke:#0F2A33}.dev{stroke:#0B6B74}.ring{stroke:#0B6B74;fill:#FFFFFF}
.sand{fill:#C2A27C}.sl{stroke:#C2A27C}.ochre{fill:#B07818}.ol{stroke:#B07818}.deep{stroke:#A88B66}.soft{fill:#E3F0F1}.link{stroke:#0F2A33}.ink{fill:#0F2A33}
@media (prefers-color-scheme:dark){.bg{fill:#16303A}.paper{fill:#E6EEF0}.edge{stroke:#0E1F25}.dev{stroke:#5CC2C9}.ring{stroke:#5CC2C9;fill:#E6EEF0}.ochre{fill:#E0B65A}.ol{stroke:#E0B65A}.soft{fill:#CFDCDF}.link{stroke:#A9BDC1}}
</style>"""
L, R, CY = 598, 1196, 300


def link():
    return (
        f'<path class="link" d="M760 {CY} H862 M938 {CY} H1040" stroke-width="{W}"/>'
        f'<circle class="ring" cx="900" cy="{CY}" r="36" stroke-width="{W}"/>'
        f'<rect class="sand" x="885" y="285" width="30" height="30" rx="4"/>'
    )


def card(cx, w=236, h=184, cy=CY):
    return f'<rect class="paper edge" x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="20" stroke-width="{W}"/>'


def person(cx, cy, s=1.0):
    r = 20 * s
    return (
        f'<circle class="sand edge" cx="{cx}" cy="{cy - 26 * s}" r="{r}" stroke-width="{W}"/>'
        f'<path class="sand edge" d="M{cx - 36 * s} {cy + 30 * s} V{cy + 22 * s} A{36 * s} {30 * s} 0 0 1 {cx + 36 * s} {cy + 22 * s} V{cy + 30 * s} Z" stroke-width="{W}"/>'
    )


def lines(x, y, widths, gap=24):
    return "".join(
        f'<path class="sl" d="M{x} {y + i * gap} H{x + w}" stroke-width="{W + 1}"/>'
        for i, w in enumerate(widths)
    )


def fingerprint(cx, cy):
    out = ""
    for i, r in enumerate((14, 28, 42, 56)):
        a0, a1 = (200, 520) if i % 2 == 0 else (210, 500)
        x0, y0 = (
            cx + r * math.cos(math.radians(a0)),
            cy + r * math.sin(math.radians(a0)),
        )
        x1, y1 = (
            cx + r * math.cos(math.radians(a1 % 360)),
            cy + r * math.sin(math.radians(a1 % 360)),
        )
        out += f'<path class="sl" d="M{x0:.1f} {y0:.1f} A{r} {r} 0 1 1 {x1:.1f} {y1:.1f}" stroke-width="{W + 2}"/>'
    out += f'<path class="sl" d="M{cx} {cy - 6} V{cy + 40}" stroke-width="{W + 2}"/>'
    return out


def phone(cx):
    return (
        f'<rect class="paper dev" x="{cx - 78}" y="{CY - 136}" width="156" height="272" rx="28" stroke-width="12"/>'
        + fingerprint(cx, CY)
    )


def key(cx):
    return (
        f'<g transform="rotate(-45 {cx} {CY})">'
        f'<path class="sand edge" d="M{cx - 20} {CY - 14} H{cx + 70} V{CY + 2} H{cx + 60} V{CY + 16} H{cx + 48} V{CY + 4} H{cx + 38} V{CY + 18} H{cx + 26} V{CY + 14} H{cx - 20} Z" stroke-width="{W}"/>'
        f'<circle class="sand edge" cx="{cx - 52}" cy="{CY}" r="40" stroke-width="{W}"/>'
        f'<circle class="bg edge" cx="{cx - 62}" cy="{CY}" r="11" stroke-width="{W}"/></g>'
    )


def pencil(cx):
    return (
        f'<g transform="rotate(-45 {cx} {CY})">'
        f'<rect class="sand edge" x="{cx - 80}" y="{CY - 18}" width="150" height="36" rx="4" stroke-width="{W}"/>'
        f'<path class="deep" d="M{cx - 80} {CY - 6} H{cx + 70} M{cx - 80} {CY + 6} H{cx + 70}" stroke-width="3"/>'
        f'<rect class="paper edge" x="{cx + 70}" y="{CY - 18}" width="18" height="36" stroke-width="{W}"/>'
        f'<path class="paper edge" d="M{cx - 80} {CY - 18} L{cx - 122} {CY} L{cx - 80} {CY + 18} Z" stroke-width="{W}"/>'
        f'<path class="ink" d="M{cx - 108} {CY - 6} L{cx - 122} {CY} L{cx - 108} {CY + 6} Z"/></g>'
    )


def profile(cx):
    return (
        f'<rect class="paper edge" x="{cx - 80}" y="{CY - 130}" width="160" height="260" rx="20" stroke-width="{W}"/>'
        + person(cx, CY - 28, 1.25)
        + lines(cx - 50, CY + 62, (100, 70))
    )


def padlock(cx, cy=CY + 20):
    return (
        f'<path class="sand edge" d="M{cx - 34} {cy - 30} V{cy - 62} A34 34 0 0 1 {cx + 34} {cy - 62} V{cy - 30}" fill="none" stroke-width="{W + 14}"/>'
        f'<path class="bg" d="M{cx - 34} {cy - 30} V{cy - 62} A34 34 0 0 1 {cx + 34} {cy - 62} V{cy - 30}" fill="none" stroke-width="{W + 6}" style="stroke:none"/>'
        f'<rect class="sand edge" x="{cx - 62}" y="{cy - 36}" width="124" height="104" rx="14" stroke-width="{W}"/>'
        f'<circle class="ochre" cx="{cx}" cy="{cy + 8}" r="12"/><path class="ol" d="M{cx} {cy + 12} V{cy + 38}" stroke-width="10" stroke-linecap="round"/>'
    )


def shackle(cx, cy=CY + 20):
    # two-tone shackle: sand band with ink edges
    p = f"M{cx - 34} {cy - 30} V{cy - 62} A34 34 0 0 1 {cx + 34} {cy - 62} V{cy - 30}"
    return (
        f'<path class="edge" d="{p}" fill="none" stroke-width="22"/>'
        f'<path class="sl" d="{p}" fill="none" stroke-width="14"/>'
    )


def lock(cx, cy=CY + 20):
    return (
        shackle(cx, cy)
        + f'<rect class="sand edge" x="{cx - 62}" y="{cy - 36}" width="124" height="104" rx="14" stroke-width="{W}"/>'
        f'<circle class="ochre" cx="{cx}" cy="{cy + 8}" r="12"/><path class="ol" d="M{cx} {cy + 12} V{cy + 38}" stroke-width="10" stroke-linecap="round"/>'
    )


def document(cx):
    x0, y0, w, h, f = cx - 82, CY - 110, 164, 220, 38
    return (
        f'<path class="paper edge" d="M{x0 + 14} {y0} H{x0 + w - f} L{x0 + w} {y0 + f} V{y0 + h - 14} Q{x0 + w} {y0 + h} {x0 + w - 14} {y0 + h} H{x0 + 14} Q{x0} {y0 + h} {x0} {y0 + h - 14} V{y0 + 14} Q{x0} {y0} {x0 + 14} {y0} Z" stroke-width="{W}"/>'
        f'<path class="soft edge" d="M{x0 + w - f} {y0} V{y0 + f - 10} Q{x0 + w - f} {y0 + f} {x0 + w - f + 10} {y0 + f} H{x0 + w}" stroke-width="{W}"/>'
        + lines(x0 + 30, y0 + 76, (100, 100, 100, 64))
    )


def chart(cx):
    return (
        card(cx)
        + f'<polyline class="sl" points="{cx - 86},{CY + 50} {cx - 36},{CY + 8} {cx + 26},{CY + 6} {cx + 78},{CY - 44}" fill="none" stroke-width="{W + 1}"/>'
        f'<circle class="sand" cx="{cx - 36}" cy="{CY + 8}" r="10"/><circle class="sand" cx="{cx + 26}" cy="{CY + 6}" r="10"/><circle class="ochre" cx="{cx + 78}" cy="{CY - 44}" r="12"/>'
    )


def coin(cx):
    return f'<circle class="sand edge" cx="{cx}" cy="{CY}" r="76" stroke-width="{W}"/><circle class="deep" cx="{cx}" cy="{CY}" r="54" fill="none" stroke-width="{W}"/>'


def members(cx):
    return card(cx) + person(cx - 44, CY + 6) + person(cx + 44, CY + 6)


def checklist(cx):
    return (
        card(cx)
        + f'<path class="ol" d="M{cx - 86} {CY - 38} l12 12 l22 -24" fill="none" stroke-width="{W + 3}"/>'
        + lines(cx - 40, CY - 36, (120, 120, 120), gap=40)
    )


def envelope(cx):
    x0, y0, w, h = cx - 110, CY - 56, 220, 140
    return (
        f'<rect class="sand edge" x="{cx - 74}" y="{CY - 106}" width="148" height="110" rx="8" stroke-width="{W}"/>'
        f'<path class="paper edge" d="M{x0} {y0} L{cx} {y0 + 76} L{x0 + w} {y0} V{y0 + h - 12} Q{x0 + w} {y0 + h} {x0 + w - 12} {y0 + h} H{x0 + 12} Q{x0} {y0 + h} {x0} {y0 + h - 12} Z" stroke-width="{W}"/>'
        f'<path class="edge" d="M{x0} {y0 + h - 4} L{cx - 30} {y0 + 60} M{x0 + w} {y0 + h - 4} L{cx + 30} {y0 + 60}" stroke-width="{W}"/>'
    )


def invitee(cx):
    return (
        card(cx)
        + person(cx - 14, CY + 6)
        + f'<path class="ol" d="M{cx + 56} {CY - 20} V{CY + 12} M{cx + 40} {CY - 4} H{cx + 72}" stroke-width="{W + 3}"/>'
    )


def dashboard(cx):
    return (
        card(cx, 250, 190)
        + f'<rect class="soft" x="{cx - 105}" y="{CY - 75}" width="210" height="52" rx="10"/>'
        f'<rect class="soft" x="{cx - 105}" y="{CY - 9}" width="98" height="64" rx="10"/><rect class="soft" x="{cx + 7}" y="{CY - 9}" width="98" height="64" rx="10"/>'
    )


def plant(cx):
    return (
        f'<path class="sand edge" d="M{cx - 40} {CY + 20} H{cx + 40} L{cx + 30} {CY + 92} H{cx - 30} Z" stroke-width="{W}"/>'
        f'<path class="sl" d="M{cx} {CY + 20} V{CY - 60}" stroke-width="{W + 2}"/>'
        f'<path class="sand edge" d="M{cx} {CY - 10} C{cx - 60} {CY - 10} {cx - 70} {CY - 60} {cx - 60} {CY - 70} C{cx - 20} {CY - 66} {cx - 4} {CY - 40} {cx} {CY - 10} Z" stroke-width="{W}"/>'
        f'<path class="sand edge" d="M{cx} {CY - 34} C{cx + 56} {CY - 34} {cx + 66} {CY - 86} {cx + 56} {CY - 96} C{cx + 18} {CY - 92} {cx + 4} {CY - 66} {cx} {CY - 34} Z" stroke-width="{W}"/>'
        f'<circle class="ochre" cx="{cx}" cy="{CY - 66}" r="10"/>'
    )


def folder(cx):
    x0, y0, w, h = cx - 120, CY - 80, 240, 170
    return (
        f'<path class="paper edge" d="M{x0 + 14} {y0} H{x0 + 82} L{x0 + 102} {y0 + 24} H{x0 + w - 14} Q{x0 + w} {y0 + 24} {x0 + w} {y0 + 38} V{y0 + h - 14} Q{x0 + w} {y0 + h} {x0 + w - 14} {y0 + h} H{x0 + 14} Q{x0} {y0 + h} {x0} {y0 + h - 14} V{y0 + 14} Q{x0} {y0} {x0 + 14} {y0} Z" stroke-width="{W}"/>'
        f'<path class="edge" d="M{x0} {y0 + 48} H{x0 + w}" stroke-width="{W}"/>'
    )


def book(cx):
    return (
        f'<path class="paper edge" d="M{cx} {CY - 70} C{cx - 40} {CY - 96} {cx - 100} {CY - 96} {cx - 130} {CY - 80} V{CY + 90} C{cx - 100} {CY + 74} {cx - 40} {CY + 74} {cx} {CY + 100} Z" stroke-width="{W}"/>'
        f'<path class="paper edge" d="M{cx} {CY - 70} C{cx + 40} {CY - 96} {cx + 100} {CY - 96} {cx + 130} {CY - 80} V{CY + 90} C{cx + 100} {CY + 74} {cx + 40} {CY + 74} {cx} {CY + 100} Z" stroke-width="{W}"/>'
        + lines(cx - 104, CY - 36, (72, 72, 52), gap=30)
        + lines(cx + 32, CY - 36, (72, 72, 52), gap=30)
        + f'<path class="ochre" d="M{cx + 70} {CY - 90} V{CY - 30} L{cx + 82} {CY - 42} L{cx + 94} {CY - 30} V{CY - 92} Z"/>'
    )


def lamp(cx):
    return (
        f'<path class="sl" d="M{cx - 40} {CY + 100} L{cx - 10} {CY - 20} L{cx + 40} {CY - 60}" fill="none" stroke-width="{W + 4}"/>'
        f'<path class="sand edge" d="M{cx + 10} {CY - 96} L{cx + 86} {CY - 40} L{cx + 60} {CY - 8} Z" stroke-width="{W}"/>'
        f'<rect class="sand edge" x="{cx - 86}" y="{CY + 96}" width="96" height="16" rx="8" stroke-width="{W}"/>'
    )


PICTURES = {
    "passkey-aanmelden-met-vingerafdruk": (
        phone(L),
        key(R),
        "Een telefoon met een vingerafdruk, via Weeto verbonden met een sleutel: aanmelden met een passkey.",
    ),
    "account-naam-en-e-mailadres-wijzigen": (
        profile(L),
        pencil(R),
        "Een profielkaart, via Weeto verbonden met een potlood: je naam en e-mailadres wijzigen.",
    ),
    "leden-uitnodigen-en-rechten-geven": (
        members(L),
        checklist(R),
        "Een kaart met twee personen, via Weeto verbonden met een lijst met een vinkje: leden en hun rechten.",
    ),
    "gegevens-en-privacy": (
        document(L),
        lock(R),
        "Een document, via Weeto verbonden met een slot: je gegevens blijven van jou.",
    ),
    "beleggen-inzicht-in-je-beleggingen": (
        chart(L),
        coin(R),
        "Een kaart met een stijgende lijn, via Weeto verbonden met een munt: beleggen.",
    ),
    "uitnodiging-voor-een-weeto": (
        envelope(L),
        invitee(R),
        "Een envelop, via Weeto verbonden met een kaart met een nieuw lid: een uitnodiging.",
    ),
    "leeg-overzicht": (
        dashboard(L),
        plant(R),
        "Een leeg overzicht, via Weeto verbonden met een plantje: hier komt straks je overzicht.",
    ),
    "nog-geen-rechten": (
        folder(L),
        lock(R),
        "Een map, via Weeto verbonden met een slot: je hebt hier nog geen rechten.",
    ),
    "helpcentrum-uitleg-en-antwoorden": (
        book(L),
        lamp(R),
        "Een open boek, via Weeto verbonden met een lamp: uitleg en antwoorden.",
    ),
}
# Each crop is centred on what is drawn, not on the ring: objects differ in
# width, and an empty screen showed a wide margin on one side only.
# Width and height of each crop; the leeg crop leaves room around the drawing.
CROPS = {"kop": (1800, 600), "kaart": (1500, 600), "leeg": (1100, 1100), "stap": (1500, 600), "klein": (1240, 560)}


def _on(light, dark):
    return STYLE.replace(".bg{fill:#F2F7F7}", f".bg{{fill:{light}}}").replace(
        ".bg{fill:#16303A}", f".bg{{fill:{dark}}}"
    )


STYLES = {
    # On a soft ground the usual ground disappears; stap has that of a card
    # (--w-color-surface), light and dark.
    "stap": _on("#FFFFFF", "#12262D"),
    # Small and on white the usual ground is too faint to see.
    "klein": _on("#E9F3F3", "#1B3A44"),
}


def centre(left, right):
    """The middle of what is drawn (needs svgelements: pip install svgelements)."""
    import io

    from svgelements import SVG

    drawing = f'<svg xmlns="http://www.w3.org/2000/svg"><g fill="none">{left}{link()}{right}</g></svg>'
    x0, y0, x1, y1 = SVG.parse(io.StringIO(drawing)).bbox()
    return (x0 + x1) / 2, (y0 + y1) / 2


def view_box(crop, middle):
    width, height = CROPS[crop]
    x, y = middle
    return f"{round(x - width / 2)} {round(y - height / 2)} {width} {height}"


def svg(left, right, label, vb, style=STYLE):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">{style}'
        f'<rect class="bg" x="-500" y="-500" width="2800" height="1600"/>'
        f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{left}{link()}{right}</g></svg>\n'
    )


if __name__ == "__main__":
    for name, (left, right, label) in PICTURES.items():
        middle = centre(left, right)
        for crop in CROPS:
            (OUT / f"{name}-{crop}.svg").write_text(
                svg(
                    left,
                    right,
                    label,
                    view_box(crop, middle),
                    STYLES.get(crop, STYLE),
                )
            )
    print(len(list(OUT.iterdir())), "files")
