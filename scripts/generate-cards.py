#!/usr/bin/env python3
"""Generate profile banner + site entry cards.

Layout follows the top banner: text on the left, icon inside concentric
circles on the right, diagonal line texture, one theme color per project.
Content is kept small with generous whitespace. Run from repo root:
    python3 scripts/generate-cards.py
"""
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
CARDS = os.path.join(ROOT, "assets", "cards")
ICONS = os.path.join(ROOT, "assets", "icons")
FONT = "'PingFang SC','Microsoft YaHei',sans-serif"

# file, title, english, desc, domain, theme, bg-from, bg-to, icon
SITES = [
    ("ai-solutions", "AI 解决方案库", "AI SOLUTIONS",
     "每天更新的解决方案，复制给你的 AI 直接照着落地",
     "siyuanlab.vercel.app", "#C4623F", "#1a1714", "#3a2418", "solutions"),
    ("video-prompt-studio", "视频提示词工坊", "VIDEO PROMPT STUDIO",
     "选画风、选构图、过剧本闸门 · 26 种画风 · 14 种构图完整样卡",
     "siyuanjun.github.io/video-prompt-studio", "#ff6b2c", "#191210", "#3d1e0d", "video"),
    ("workbench", "工作台入口", "WORKBENCH ENTRANCE",
     "所有站点的总索引 · 3D 展位墙 + 平面清单",
     "siyuanjun.github.io", "#e86a3c", "#171512", "#33240f", "home"),
    ("software-factory", "软件研发工厂", "SOFTWARE FACTORY",
     "3D 产线看软件研发全流程 · 8 工位 · 30 台机器 · 6 台设施",
     "siyuanjun.github.io/software-factory", "#FFD166", "#12161a", "#2e2a12", "factory"),
    ("showcase", "工程作品展台", "SHOWCASE",
     "3D 展厅里的能力档案与可视化工程",
     "siyuanjun.github.io/showcase", "#5eead4", "#0f1716", "#12332e", "showcase"),
    ("skill-flow-viz", "Skill 执行流程", "SKILL FLOW VIZ",
     "核心 Skill 工程执行流程总览 · 每一步谁在干什么",
     "siyuanjun.github.io/skill-flow-viz", "#38bdf8", "#0f141c", "#12283d", "skill"),
    ("ontology-brain-visual", "Ontology-Brain", "ONTOLOGY BRAIN",
     "本体大脑可视化 · 知识结构长什么样直接看",
     "siyuanjun.github.io/ontology-brain-visual", "#a78bfa", "#14121c", "#2a2145", "brain"),
    ("engineering-basis", "判定车间", "ENGINEERING BASIS",
     "工程判定依据车间 · 结论之前先摆判定标准",
     "siyuanjun.github.io/engineering-basis", "#cbd5e1", "#14161a", "#262a31", "judge"),
    ("daily-question", "每天一问", "DAILY QUESTION",
     "三分钟练一个别人不会问的问题",
     "siyuanjun.github.io/daily-question", "#E63329", "#1a1211", "#3a1712", "question"),
    ("corgi-guide", "柯基指南", "CORGI GUIDE",
     "柯基饲养小指南",
     "siyuanjun.github.io/corgi-guide", "#F59E0B", "#1a150d", "#3d2a08", "corgi"),
]

SECTIONS = [
    ("section-main", "主力产品", "MAIN PRODUCTS", "#f97316"),
    ("section-viz", "工程可视化", "ENGINEERING VISUALS", "#5eead4"),
    ("section-apps", "小应用", "SMALL APPS", "#F59E0B"),
]


def icon_paths(name):
    with open(os.path.join(ICONS, name + ".svg")) as f:
        svg = f.read()
    return svg[svg.index(">") + 1: svg.rindex("</svg>")]


def diagonals(width, height, color):
    lines = []
    x = -height
    while x < width:
        lines.append(f'<path d="M{x} {height} L{x + height} 0"/>')
        x += 60
    return (f'<g stroke="{color}" stroke-width="1" opacity="0.28">'
            + "".join(lines) + "</g>")


def card(site):
    name, title, en, desc, domain, theme, bg0, bg1, icon = site
    w, h = 1200, 190
    cx, cy = 1046, 78  # icon center, upper right like the banner
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg0}"/><stop offset="1" stop-color="{bg1}"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#g)" rx="18"/>
{diagonals(w, h, theme)}
<circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="{theme}" stroke-width="1.6" opacity="0.75"/>
<circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="{theme}" stroke-width="1.4" opacity="0.55"/>
<g transform="translate({cx - 17},{cy - 17}) scale(1.42)" fill="none" stroke="{theme}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icon_paths(icon)}</g>
<text x="64" y="72" font-family="{FONT}" font-size="27" font-weight="700" fill="#faf7f2">{title}</text>
<text x="66" y="98" font-family="monospace" font-size="11" letter-spacing="3" fill="{theme}">{en}</text>
<text x="64" y="128" font-family="{FONT}" font-size="14" fill="#c9b8a8">{desc}</text>
<text x="64" y="162" font-family="{FONT}" font-size="12" font-weight="700" fill="{theme}">打开站点 →</text>
<text x="1136" y="162" text-anchor="end" font-family="monospace" font-size="11" fill="#8a8578">{domain}</text>
</svg>
'''


def section(sec):
    name, title, en, theme = sec
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="56" '
            f'viewBox="0 0 1200 56"><rect width="1200" height="56" rx="14" fill="#111827"/>'
            f'<rect x="40" y="17" width="4" height="22" rx="2" fill="{theme}"/>'
            f'<text x="58" y="36" font-family="{FONT}" font-size="16" font-weight="700" fill="#f9fafb">{title}</text>'
            f'<text x="1160" y="35" text-anchor="end" font-family="monospace" font-size="10" letter-spacing="3" fill="#9ca3af">{en}</text></svg>\n')


def banner():
    w, h = 1200, 210
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a1714"/><stop offset="1" stop-color="#3a2418"/></linearGradient></defs>
<rect width="{w}" height="{h}" fill="url(#g)" rx="18"/>
{diagonals(w, h, "#c96442")}
<circle cx="1046" cy="70" r="40" fill="none" stroke="#e8a87c" stroke-width="1.8" opacity="0.8"/>
<circle cx="1046" cy="70" r="23" fill="none" stroke="#c96442" stroke-width="1.8"/>
<circle cx="1046" cy="70" r="6" fill="#e8a87c"/>
<text x="64" y="104" font-family="{FONT}" font-size="34" font-weight="700" fill="#faf7f2">siYuanJun</text>
<text x="66" y="136" font-family="{FONT}" font-size="13" letter-spacing="4" fill="#c9b8a8">作品 · WORKS</text>
</svg>
'''


def main():
    os.makedirs(CARDS, exist_ok=True)
    with open(os.path.join(ROOT, "assets", "banner.svg"), "w") as f:
        f.write(banner())
    for site in SITES:
        with open(os.path.join(CARDS, site[0] + ".svg"), "w") as f:
            f.write(card(site))
    for sec in SECTIONS:
        with open(os.path.join(CARDS, sec[0] + ".svg"), "w") as f:
            f.write(section(sec))
    print("generated banner +", len(SITES), "cards +", len(SECTIONS), "sections")


if __name__ == "__main__":
    main()
