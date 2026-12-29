# -*- coding: utf-8 -*-
"""Line illustrations for the treatment cards (assets/img/illust/*.svg).
One consistent style: thin rose-wood line, soft fills, transparent background.
Run: python3 tools/illust.py"""
import math, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img" / "illust"
OUT.mkdir(parents=True, exist_ok=True)

LINE = "#5e4a42"     # soft pencil brown
SOFT = "#ead8d0"     # soft rose fill
CREAM = "#fffaf6"    # tooth fill
SAGE = "#8a9a7f"
SAGE_SOFT = "#dfe5d8"
GOLD = "#c9a46a"

# molar outline, centred on (0,0), ~80 x 110
TOOTH = ("M-40,-38 C-40,-62 -22,-66 -10,-58 C-4,-54 4,-54 10,-58 C22,-66 40,-62 40,-38 "
         "C40,-16 34,-4 30,22 C27,42 22,54 14,54 C6,54 6,32 0,32 C-6,32 -6,54 -14,54 "
         "C-22,54 -27,42 -30,22 C-34,-4 -40,-16 -40,-38 Z")
# incisor outline
INC = "M-14,-30 C-14,-38 14,-38 14,-30 L16,18 C16,30 -16,30 -16,18 Z"


def tooth(x, y, s=1.0, rot=0, fill=CREAM, sw=2.4):
    return (f'<path d="{TOOTH}" transform="translate({x},{y}) rotate({rot}) scale({s})" '
            f'fill="{fill}" stroke="{LINE}" stroke-width="{sw / s:.2f}" stroke-linejoin="round"/>')


def sparkle(x, y, r, color=GOLD):
    return ""  # no sparkles: they made the drawings look computer made


FILTERS = (
    # two slightly different wobbles: drawing the lines twice gives a hand sketched look
    '<filter id="h1" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed="3" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>'
    '<filter id="h2" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="11" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="G" yChannelSelector="R"/></filter>'
    # watercolour wash: uneven edge and uneven tone
    '<filter id="wash" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="3" seed="7" result="n"/>'
    '<feDisplacementMap in="SourceGraphic" in2="n" scale="46" xChannelSelector="R" yChannelSelector="G" result="d"/>'
    '<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="5" result="g"/>'
    '<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.9 1.05" result="ga"/>'
    '<feComposite in="d" in2="ga" operator="in"/><feGaussianBlur stdDeviation="0.6"/></filter>'
)


def svg(body, title):
    import re
    washes = "".join(re.findall(r'<ellipse[^>]*data-wash[^>]*/>', body))
    art = re.sub(r'<ellipse[^>]*data-wash[^>]*/>', "", body)
    lines = re.sub(r'fill="[^"]*"', 'fill="none"', art)   # second pass: outlines only
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{FILTERS}</defs>'
            f'<g filter="url(#wash)" opacity=".78">{washes}</g>'
            f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#h1)">{art}</g>'
            f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#h2)" opacity=".5">{lines}</g></svg>\n')


def blob(cx, cy, rx, ry, color):
    return f'<ellipse data-wash="1" cx="{cx}" cy="{cy}" rx="{rx * .9:.0f}" ry="{ry * .86:.0f}" fill="{color}"/>'


ART = {}

# 1 bite: upper and lower molar meeting on a level line
ART["occlusion"] = ("咬み合わせ", blob(200, 155, 120, 110, SOFT) + tooth(200, 102, .82, 180) + tooth(200, 205, .82) +
    f'<path d="M92,153 H308" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="2 7"/>'
    f'<circle cx="86" cy="153" r="5" fill="{LINE}"/><circle cx="314" cy="153" r="5" fill="{LINE}"/>'
    f'<path d="M70,128 Q86,112 102,128" stroke="{SAGE}" stroke-width="2"/><path d="M298,128 Q314,112 330,128" stroke="{SAGE}" stroke-width="2"/>')

# 2 gums: tooth with a healthy gum line
ART["perio"] = ("歯周病", blob(200, 160, 118, 112, SAGE_SOFT) + tooth(200, 140, 1.05) +
    f'<path d="M110,176 C140,150 165,196 200,170 C235,196 260,150 290,176 L290,228 C290,244 280,252 264,252 L136,252 C120,252 110,244 110,228 Z" fill="{SOFT}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M150,214 q8,-8 16,0 M226,222 q8,-8 16,0" stroke="{LINE}" stroke-width="1.8"/>'
    + sparkle(286, 92, 11) + sparkle(116, 104, 7))

# 3 caries: tooth with a neat white filling
ART["caries"] = ("虫歯治療", blob(200, 150, 112, 112, SOFT) + tooth(200, 152, 1.25) +
    f'<path d="M180,108 C186,98 214,98 220,108 C224,118 214,128 200,128 C186,128 176,118 180,108 Z" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>'
    + sparkle(280, 96, 12) + sparkle(304, 128, 6) + sparkle(122, 210, 7, SAGE))

# children: a U shaped trainer around a small tooth
ART["kids"] = ("子どものお口を育てる歯科", blob(200, 150, 118, 108, SAGE_SOFT) +
    f'<path d="M104,100 C104,252 296,252 296,100 L260,100 C260,204 140,204 140,100 Z" fill="{SOFT}" stroke="{LINE}" stroke-width="2.4"/>'
    + tooth(200, 112, 0.72) +
    f'<path d="M122,108 C124,226 276,226 278,108" stroke="{LINE}" stroke-width="2"/>')

# 4 denture: U shaped arch with a row of teeth
def arch():
    out = [f'<path d="M108,96 C108,236 292,236 292,96 L262,96 C262,196 138,196 138,96 Z" fill="{SOFT}" stroke="{LINE}" stroke-width="2.4"/>']
    n = 12
    for i in range(n):
        t = math.pi * (i + .5) / n
        x = 200 - 77 * math.cos(t)
        y = 104 + 92 * math.sin(t)
        ang = math.degrees(math.atan2(92 * math.cos(t), 77 * math.sin(t)))
        w = 9 if 3 <= i <= 8 else 11
        out.append(f'<rect x="{x - w:.1f}" y="{y - 10:.1f}" width="{2 * w}" height="20" rx="7" fill="{CREAM}" stroke="{LINE}" stroke-width="2" transform="rotate({-ang:.1f} {x:.1f} {y:.1f})"/>')
    return "".join(out)
ART["denture"] = ("入れ歯", blob(200, 150, 128, 108, SAGE_SOFT) + arch() + sparkle(316, 84, 9))

# 5 aligner: front teeth with a clear tray over them
def front_row(y=150):
    xs = [128, 164, 200, 236, 272]
    return "".join(f'<path d="{INC}" transform="translate({x},{y}) scale({1.05 if x in (164, 200, 236) else .95})" fill="{CREAM}" stroke="{LINE}" stroke-width="2.2"/>' for x in xs)
ART["aligner"] = ("マウスピース矯正", blob(200, 150, 130, 100, SOFT) + front_row() +
    f'<rect x="100" y="108" width="200" height="88" rx="30" fill="#ffffff" fill-opacity=".35" stroke="{LINE}" stroke-width="2" stroke-dasharray="7 6"/>'
    f'<path d="M318,120 l16,0 M326,112 l0,16" stroke="{SAGE}" stroke-width="2.4"/>')

# 6 whitening: shining tooth
ART["whitening"] = ("ホワイトニング", blob(200, 150, 112, 112, "#f3ece2") + tooth(200, 152, 1.25, fill="#ffffff") +
    f'<path d="M168,104 C172,90 186,84 198,86" stroke="{LINE}" stroke-width="2.2"/>'
    + sparkle(290, 88, 16) + sparkle(318, 140, 8) + sparkle(110, 96, 10) + sparkle(96, 200, 6))

# 7 prevention: toothbrush and tooth
ART["prevent"] = ("予防歯科", blob(200, 150, 124, 104, SAGE_SOFT) + tooth(170, 162, .95) +
    f'<g transform="rotate(-38 262 150)"><rect x="244" y="62" width="24" height="170" rx="12" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<rect x="240" y="40" width="32" height="40" rx="6" fill="{SOFT}" stroke="{LINE}" stroke-width="2.2"/>'
    f'<path d="M248,40 v-14 M256,40 v-16 M264,40 v-14" stroke="{LINE}" stroke-width="2.2"/></g>'
    + sparkle(112, 98, 9))

# 8 nutrition: leaf and capsule
ART["nutrition"] = ("栄養学的血液検査", blob(200, 150, 124, 104, SOFT) +
    f'<path d="M150,214 C110,170 128,104 214,92 C222,170 196,206 150,214 Z" fill="{SAGE_SOFT}" stroke="{SAGE}" stroke-width="2.4"/>'
    f'<path d="M150,214 C168,170 186,138 206,104" stroke="{SAGE}" stroke-width="2"/>'
    f'<g transform="rotate(35 262 170)"><rect x="236" y="130" width="52" height="96" rx="26" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M236,178 h52 v22 a26,26 0 0 1 -52,0 Z" fill="{LINE}" fill-opacity=".85"/></g>'
    + sparkle(300, 96, 9))

# 9 body balance: figure with plumb line
ART["seitai"] = ("整体", blob(200, 150, 112, 112, SAGE_SOFT) +
    f'<path d="M200,58 V250" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="2 7"/>'
    f'<circle cx="200" cy="88" r="20" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M200,110 C196,140 204,170 200,200 M156,132 C176,122 224,122 244,132 M200,200 L180,248 M200,200 L220,248" stroke="{LINE}" stroke-width="2.6"/>'
    f'<path d="M140,132 h120" stroke="{SAGE}" stroke-width="2"/><circle cx="140" cy="132" r="4" fill="{SAGE}"/><circle cx="260" cy="132" r="4" fill="{SAGE}"/>')

# 10 Super Lizer: warm light rays
ART["superlizer"] = ("スーパーライザー", blob(200, 150, 124, 108, "#f3e6dc") +
    f'<circle cx="200" cy="150" r="34" fill="{GOLD}" fill-opacity=".9"/>'
    f'<circle cx="200" cy="150" r="56" stroke="{GOLD}" stroke-width="2"/>'
    f'<circle cx="200" cy="150" r="80" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="3 9"/>'
    + "".join(f'<path d="M{200 + 66 * math.cos(a):.1f},{150 + 66 * math.sin(a):.1f} L{200 + 98 * math.cos(a):.1f},{150 + 98 * math.sin(a):.1f}" stroke="{LINE}" stroke-width="2.4"/>'
              for a in [i * math.pi / 4 + math.pi / 8 for i in range(8)]))

# 11 floss: two teeth with floss between them
ART["floss"] = ("デンタルフロス", blob(200, 150, 124, 106, SOFT) + tooth(156, 160, .9) + tooth(244, 160, .9) +
    f'<path d="M150,64 C176,96 196,108 200,150 C204,108 224,96 250,64" stroke="{SAGE}" stroke-width="2.6"/>'
    f'<path d="M140,58 l10,6 M250,64 l10,-6" stroke="{SAGE}" stroke-width="2.6"/>' + sparkle(300, 92, 9))

# 12 interdental brush: small brush going between two teeth
def ibrush():
    out = [f'<g transform="rotate(-28 238 196)"><rect x="232" y="196" width="12" height="80" rx="6" fill="{CREAM}" stroke="{LINE}" stroke-width="2.2"/>',
           f'<path d="M238,196 V128" stroke="{LINE}" stroke-width="1.8"/>']
    for k in range(9):
        y = 132 + k * 7
        w = 9 - abs(k - 4) * 0.9
        out.append(f'<path d="M{238 - w:.1f},{y} H{238 + w:.1f}" stroke="{GOLD}" stroke-width="2"/>')
    out.append('</g>')
    return "".join(out)
ART["interdental"] = ("歯間ブラシ", blob(200, 150, 124, 106, SAGE_SOFT) + tooth(152, 150, .85) + tooth(232, 150, .85) + ibrush() + sparkle(108, 92, 8))

# 13 brushing: toothbrush on the gum line with the two lines to focus on
ART["brushing"] = ("歯磨きのポイント", blob(200, 150, 124, 106, SOFT) + tooth(176, 156, 1.05) +
    f'<path d="M134,196 C160,186 192,186 218,196" stroke="#6f8fb0" stroke-width="3" stroke-dasharray="1 7"/>'
    f'<path d="M216,110 C222,140 222,170 216,196" stroke="#c0675a" stroke-width="3" stroke-dasharray="1 7"/>'
    f'<g transform="rotate(30 290 150)"><rect x="278" y="118" width="22" height="150" rx="11" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<rect x="274" y="92" width="30" height="36" rx="6" fill="{SAGE_SOFT}" stroke="{LINE}" stroke-width="2.2"/>'
    f'<path d="M281,92 v-13 M289,92 v-15 M297,92 v-13" stroke="{LINE}" stroke-width="2.2"/></g>')

# ---- treatment flow (drawings instead of step numbers)
# first visit: two people talking over a cup of coffee
ART["flow-first"] = ("初診・カウンセリング", blob(200, 150, 130, 104, SOFT) +
    f'<path d="M96,92 C96,74 110,66 128,66 L196,66 C214,66 226,76 226,92 L226,118 C226,134 214,142 196,142 L150,142 L124,164 L130,142 C108,142 96,134 96,118 Z" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M122,92 H200 M122,112 H178" stroke="{LINE}" stroke-width="2"/>'
    f'<path d="M206,150 C206,136 216,128 232,128 L282,128 C298,128 308,136 308,150 L308,170 C308,184 298,192 282,192 L276,192 L282,212 L256,192 L232,192 C216,192 206,184 206,170 Z" fill="{SAGE_SOFT}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M230,152 H286 M230,170 H266" stroke="{LINE}" stroke-width="2"/>'
    f'<path d="M108,204 H164 L158,244 C157,250 152,254 146,254 L126,254 C120,254 115,250 114,244 Z" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M164,212 C182,212 182,238 160,236" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M126,194 C122,186 132,184 128,176 M146,194 C142,186 152,184 148,176" stroke="{SAGE}" stroke-width="2"/>')

# gum care: tooth in the gum, toothbrush and hand mirror
ART["flow-perio"] = ("歯周病治療の流れ", blob(200, 152, 128, 106, SAGE_SOFT) + tooth(150, 138, .8) +
    f'<path d="M92,166 C112,148 130,180 150,164 C170,180 188,148 208,166 L208,206 C208,218 200,224 190,224 L110,224 C100,224 92,218 92,206 Z" fill="{SOFT}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<g transform="rotate(-32 278 150)"><rect x="268" y="92" width="20" height="150" rx="10" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<rect x="264" y="60" width="28" height="42" rx="6" fill="{CREAM}" stroke="{LINE}" stroke-width="2.2"/>'
    f'<path d="M270,60 v-13 M278,60 v-15 M286,60 v-13" stroke="{LINE}" stroke-width="2.2"/></g>'
    f'<path d="M232,236 q10,-12 20,0 M262,244 q10,-12 20,0" stroke="{SAGE}" stroke-width="2"/>')

# bite: chart on a clipboard with upper and lower teeth, and a clock for the long talk
ART["flow-occ"] = ("咬み合わせ治療の流れ", blob(200, 150, 130, 106, SOFT) +
    f'<rect x="104" y="66" width="130" height="176" rx="10" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<rect x="144" y="54" width="50" height="22" rx="8" fill="{SOFT}" stroke="{LINE}" stroke-width="2.2"/>'
    + tooth(169, 122, .36, 180, sw=2) + tooth(169, 166, .36, sw=2) +
    f'<path d="M124,144 H214" stroke="{LINE}" stroke-width="1.6" stroke-dasharray="2 6"/>'
    f'<path d="M126,206 H212 M126,222 H186" stroke="{LINE}" stroke-width="2"/>'
    f'<circle cx="282" cy="176" r="40" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M282,150 V176 L300,188" stroke="{LINE}" stroke-width="2.6"/>'
    f'<path d="M282,142 v4 M282,206 v4 M248,176 h4 M312,176 h4" stroke="{LINE}" stroke-width="2"/>')

# denture: the arch with a hand mirror
ART["flow-denture"] = ("入れ歯治療の流れ", blob(200, 150, 132, 104, SAGE_SOFT) +
    f'<g transform="translate(-52,6) scale(.82)">{arch()}</g>'
    f'<circle cx="296" cy="122" r="44" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M272,104 C280,94 294,90 306,94" stroke="{LINE}" stroke-width="2"/>'
    f'<path d="M296,166 L296,236" stroke="{LINE}" stroke-width="9"/><path d="M296,166 L296,236" stroke="{CREAM}" stroke-width="4"/>'
    f'<path d="M278,132 q18,16 36,0" stroke="{LINE}" stroke-width="2.4"/>')

# check ups: calendar with a tooth and a tick
ART["flow-maintenance"] = ("定期健診・メインテナンス", blob(200, 152, 128, 106, SOFT) +
    f'<rect x="108" y="78" width="184" height="162" rx="12" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M108,116 H292" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M150,64 V94 M250,64 V94" stroke="{LINE}" stroke-width="5"/>'
    + tooth(168, 180, .5, sw=2.2) +
    f'<path d="M222,178 L242,198 L276,150" stroke="{SAGE}" stroke-width="6"/>'
    f'<path d="M132,222 h18 M160,222 h18 M188,222 h18" stroke="{LINE}" stroke-width="2" stroke-dasharray="1 5"/>')


# oral analysis: a standing figure and a tooth joined by a dotted line, with a magnifying glass
ART["kaiseki"] = ("口腔解析歯科", blob(200, 150, 130, 106, SAGE_SOFT) +
    f'<circle cx="128" cy="86" r="19" fill="{CREAM}" stroke="{LINE}" stroke-width="2.4"/>'
    f'<path d="M128,107 C124,138 132,166 128,196 M92,130 C108,120 148,120 164,130 M128,196 L112,244 M128,196 L144,244" stroke="{LINE}" stroke-width="2.6"/>'
    f'<path d="M152,100 C190,84 214,96 236,116" stroke="{LINE}" stroke-width="1.8" stroke-dasharray="2 7"/>'
    + tooth(262, 150, .62, sw=2.2) +
    f'<circle cx="262" cy="150" r="52" fill="#ffffff" fill-opacity=".25" stroke="{LINE}" stroke-width="2.6"/>'
    f'<path d="M300,188 L330,224" stroke="{LINE}" stroke-width="8"/><path d="M300,188 L330,224" stroke="{CREAM}" stroke-width="3"/>')

# oral surgery: open mouth with tongue, and the jaw joint marked
ART["geka"] = ("口腔外科", blob(200, 150, 128, 104, SOFT) +
    f'<path d="M104,150 C124,108 170,100 200,116 C230,100 276,108 296,150 C270,206 130,206 104,150 Z" fill="{CREAM}" stroke="{LINE}" stroke-width="2.6"/>'
    f'<path d="M126,150 C160,132 240,132 274,150 C246,176 154,176 126,150 Z" fill="#ffffff" stroke="{LINE}" stroke-width="2.2"/>'
    f'<path d="M150,160 C168,148 232,148 250,160 C236,182 164,182 150,160 Z" fill="{SOFT}" stroke="{LINE}" stroke-width="2.2"/>'
    f'<path d="M200,152 V176" stroke="{LINE}" stroke-width="1.8"/>'
    f'<path d="M146,142 h16 M170,138 h16 M194,137 h14 M216,138 h16 M240,142 h14" stroke="{LINE}" stroke-width="2"/>'
    f'<circle cx="318" cy="96" r="13" fill="{SAGE_SOFT}" stroke="{SAGE}" stroke-width="2.2"/>'
    f'<path d="M306,104 C298,116 296,128 296,140" stroke="{SAGE}" stroke-width="2" stroke-dasharray="2 6"/>')


for key, (title, body) in ART.items():
    (OUT / f"{key}.svg").write_text(svg(body, title), encoding="utf-8")
print("wrote", len(ART), "illustrations to", OUT)
