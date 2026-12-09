"""Builds the hand-authored animated SVGs (tech stack, skills map, journey). Run: python scripts/static_graphics.py"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import generate_stats as g  # reuse frame(), fonts and escaping

FONT, MONO, esc = g.FONT, g.MONO, g.esc
OUT = "assets"

GROUPS = [
    ("Languages", "#36BCF7", ["C++", "C", "Python", "JavaScript", "TypeScript", "Java", "Kotlin", "Dart", "PHP", "HTML", "CSS", "SQL"]),
    ("Web & Mobile", "#8b5cf6", ["React.js", "Node.js", "Express", "Bootstrap", "Tailwind", "Flutter", "Android Studio"]),
    ("Databases & Cloud", "#28c840", ["MySQL", "MongoDB", "Firebase"]),
    ("Design & Tools", "#db61a2", ["Figma", "Git", "GitHub", "VS Code", "Postman", "Linux"]),
    ("Core Computer Science", "#f7b731", ["Data Structures", "Algorithms", "Operating Systems", "Artificial Intelligence",
                                          "Compiler Construction", "HCI & Graphics", "Software Engineering"]),
]


def tech_stack():
    W, y, b, k = 1000, 40, "", 0
    b += f'<text x="40" y="{y+8}" font-family="{FONT}" font-size="24" font-weight="700" fill="#e6edf3">Tech Stack</text>'
    y += 40
    for name, col, items in GROUPS:
        b += f'<text x="40" y="{y+16}" font-family="{FONT}" font-size="13" font-weight="700" letter-spacing="1.5" fill="{col}">{esc(name.upper())}</text>'
        y += 28
        x = 40
        for it in items:
            w = len(it) * 8.6 + 34
            if x + w > W - 40:
                x, y = 40, y + 44
            b += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{k*0.06:.2f}s" dur=".5s" fill="freeze"/>'
                  f'<animateTransform attributeName="transform" type="translate" values="0 8;0 0" begin="{k*0.06:.2f}s" dur=".5s" fill="freeze"/>'
                  f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".6"/>'
                  f'<circle cx="{x+16}" cy="{y+17}" r="4" fill="{col}"><animate attributeName="opacity" values="1;.3;1" dur="{2+(k%5)*.4:.1f}s" repeatCount="indefinite"/></circle>'
                  f'<text x="{x+28}" y="{y+22}" font-family="{FONT}" font-size="14" fill="#e6edf3">{esc(it)}</text></g>')
            x += w + 10
            k += 1
        y += 58
    H = y + 6
    return g.frame(W, H, b)


MAP = {
    "Languages": ("#36BCF7", ["C++", "Python", "JavaScript", "Kotlin", "Dart", "Java", "PHP"]),
    "Web": ("#8b5cf6", ["React.js", "Node.js", "HTML & CSS", "Bootstrap"]),
    "Mobile": ("#28c840", ["Flutter", "Android Studio", "Kotlin"]),
    "Computer Science": ("#f7b731", ["Data Structures", "Operating Systems", "AI", "Compilers"]),
    "Design": ("#db61a2", ["Figma", "UI / UX", "HCI"]),
}


def skills_map():
    W, H, cx, cy = 1000, 560, 500, 285
    b = f'<text x="40" y="48" font-family="{FONT}" font-size="24" font-weight="700" fill="#e6edf3">Skills Map</text>'
    angles = [-90, -28, 25, 100, 195]
    t = 0.0
    for (name, (col, leaves)), a in zip(MAP.items(), angles):
        ar = math.radians(a)
        bx, by = cx + 215 * math.cos(ar) * 1.25, cy + 150 * math.sin(ar)
        # centre -> branch
        b += (f'<line x1="{cx}" y1="{cy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="3" stroke-opacity=".8" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
              f'<animate attributeName="stroke-dashoffset" from="1" to="0" begin="{t:.2f}s" dur=".7s" fill="freeze"/></line>')
        n = len(leaves)
        vertical = abs(math.sin(ar)) > .9
        for i, lf in enumerate(leaves):
            if vertical:  # rows of up to 4 chips above / below the branch, spaced by real widths
                row = i // 4
                rowitems = leaves[row * 4:row * 4 + 4]
                ws = [len(x) * 8 + 24 for x in rowitems]
                tot = sum(ws) + 12 * (len(ws) - 1)
                lx = bx - tot / 2 + sum(ws[:i % 4]) + 12 * (i % 4) + ws[i % 4] / 2
                ly = by + (-1 if math.sin(ar) < 0 else 1) * (52 + row * 40)
            else:
                spread = min(110, 28 * (n - 1))
                la = a + (-spread / 2 + spread * i / max(n - 1, 1) if n > 1 else 0)
                lr = math.radians(la)
                lx, ly = bx + 125 * math.cos(lr) * 1.15, by + 78 * math.sin(lr)
            w = len(lf) * 8 + 24
            b += (f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="{col}" stroke-opacity=".5" stroke-width="1.5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
                  f'<animate attributeName="stroke-dashoffset" from="1" to="0" begin="{t+.5:.2f}s" dur=".6s" fill="freeze"/></line>'
                  f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t+.9+i*.08:.2f}s" dur=".4s" fill="freeze"/>'
                  f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="{3+i*.3:.1f}s" repeatCount="indefinite"/>'
                  f'<rect x="{lx-w/2:.1f}" y="{ly-13:.1f}" width="{w}" height="26" rx="13" fill="#0d1117" stroke="{col}" stroke-opacity=".7"/>'
                  f'<text x="{lx:.1f}" y="{ly+5:.1f}" text-anchor="middle" font-family="{FONT}" font-size="13" fill="#e6edf3">{esc(lf)}</text></g>')
        bw = len(name) * 9.5 + 30
        b += (f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{t+.5:.2f}s" dur=".4s" fill="freeze"/>'
              f'<rect x="{bx-bw/2:.1f}" y="{by-18:.1f}" width="{bw:.0f}" height="36" rx="18" fill="{col}"/>'
              f'<text x="{bx:.1f}" y="{by+5:.1f}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="#08090f">{esc(name)}</text></g>')
        t += .35
    b += (f'<circle cx="{cx}" cy="{cy}" r="52" fill="url(#gA)" opacity=".25"><animate attributeName="r" values="52;66;52" dur="3s" repeatCount="indefinite"/></circle>'
          f'<circle cx="{cx}" cy="{cy}" r="46" fill="url(#gA)"/>'
          f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="800" fill="#fff">Uzair</text>'
          f'<text x="{cx}" y="{cy+18}" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="800" fill="#fff">Baig</text>')
    return g.frame(W, H, b)


STEPS = [
    ("2024", "#36BCF7", ["Started shipping code", "DSA, Assembly & COA labs", "First collaboration project"]),
    ("2025", "#8b5cf6", ["Algorithms, HCI & Graphics", "First full-stack app: Prescripto", "Web & mobile projects"]),
    ("2026", "#28c840", ["50+ projects shipped", "Internships: Arch Technologies, Syntecxhub", "Cisco C++ certified"]),
    ("Next", "#f7b731", ["Growing into UI / UX design", "Bigger, polished products", "Open-source contributions"]),
]


def journey():
    W, H, ly = 1000, 360, 110
    b = f'<text x="40" y="48" font-family="{FONT}" font-size="24" font-weight="700" fill="#e6edf3">My Journey as a Developer</text>'
    b += (f'<line x1="70" y1="{ly}" x2="930" y2="{ly}" stroke="#fff" stroke-opacity=".12" stroke-width="4" stroke-linecap="round"/>'
          f'<line x1="70" y1="{ly}" x2="930" y2="{ly}" stroke="url(#gA)" stroke-width="4" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1">'
          f'<animate attributeName="stroke-dashoffset" from="1" to="0" dur="2.4s" fill="freeze"/></line>')
    for i, (yr, col, items) in enumerate(STEPS):
        x = 70 + i * (860 / 3)
        cardx = min(max(x - 105, 30), 1000 - 30 - 210)
        d = .5 + i * .6
        b += (f'<circle cx="{x:.1f}" cy="{ly}" r="0" fill="{col}"><animate attributeName="r" from="0" to="11" begin="{d:.1f}s" dur=".4s" fill="freeze"/></circle>'
              f'<circle cx="{x:.1f}" cy="{ly}" r="11" fill="none" stroke="{col}"><animate attributeName="r" values="11;24;11" begin="{d:.1f}s" dur="2.6s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values=".8;0;.8" begin="{d:.1f}s" dur="2.6s" repeatCount="indefinite"/></circle>'
              f'<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{d+.3:.1f}s" dur=".5s" fill="freeze"/>'
              f'<animateTransform attributeName="transform" type="translate" from="0 14" to="0 0" begin="{d+.3:.1f}s" dur=".5s" fill="freeze"/>'
              f'<text x="{x:.1f}" y="{ly-26}" text-anchor="middle" font-family="{FONT}" font-size="26" font-weight="800" fill="{col}">{yr}</text>'
              f'<rect x="{cardx:.1f}" y="{ly+34}" width="210" height="150" rx="14" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-opacity=".5"/>')
        for j, it in enumerate(items):
            lines = [it] if len(it) < 27 else [it[:it.rfind(" ", 0, 27)], it[it.rfind(" ", 0, 27) + 1:]]
            yy = ly + 62 + j * 40
            b += f'<circle cx="{cardx+18:.1f}" cy="{yy-4}" r="3.5" fill="{col}"/>'
            for q, ln in enumerate(lines):
                b += f'<text x="{cardx+30:.1f}" y="{yy+q*16}" font-family="{FONT}" font-size="13" fill="#e6edf3">{esc(ln)}</text>'
        b += '</g>'
    return g.frame(W, H, b)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("tech-stack", tech_stack), ("skills-map", skills_map), ("journey", journey)):
        open(f"{OUT}/{name}.svg", "w", encoding="utf-8").write(fn())
        print("wrote", name)
