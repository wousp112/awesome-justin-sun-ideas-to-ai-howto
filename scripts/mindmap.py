#!/usr/bin/env python3
"""照 思维导图.md 里的 mermaid 重画 思维导图.png 和 思维导图_dark.png。

    pip install playwright pillow && playwright install chromium-headless-shell
    python3 scripts/mindmap.py

加了新访谈，先改 思维导图.md，再跑一遍。左右怎么分写在 LEFT 里，其余的放右边。
"""
import html
import re
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
LEFT = ("金明",)
FONT = "26px 'PingFang SC','Noto Sans CJK SC','Noto Sans SC',sans-serif"
# 每条主干的底色和下边线，按出现顺序取。
LIGHT = [("#f3dfae", "#d79b28"), ("#e6e1d6", "#b9b0a0"), ("#d8e3db", "#82a48f"), ("#d9e2ee", "#7d9cc0"), ("#e3ca86", "#b98a1c")]
DARK = [("#5a4513", "#d79b28"), ("#3b3831", "#8f8675"), ("#2b3f33", "#82a48f"), ("#2a3a4d", "#7d9cc0"), ("#6e5412", "#e0ae45")]
ROW, GROUP, BRANCH, HEIGHT = 64, 20, 60, 50
GAP = (180, 110, 110)  # 中心到主干、主干到分支、分支到叶子的横向距离


def tree():
    text = re.search(r"```mermaid\nmindmap\n(.*?)```", (ROOT / "思维导图.md").read_text(encoding="utf-8"), re.S)[1]
    root, stack = None, []
    for line in text.rstrip().split("\n"):
        depth = (len(line) - len(line.lstrip())) // 2 - 1
        node = dict(text=re.sub(r"^root\(\((.*)\)\)$", r"\1", line.strip()), kids=[])
        del stack[depth:]
        if stack:
            stack[-1]["kids"].append(node)
        else:
            root = node
        stack.append(node)
    return root


def place(node, y, last):
    """从上往下排叶子，父节点放在孩子中间。返回下一个可用的 y。"""
    if not node["kids"]:
        node["y"] = y
        return y + ROW
    for kid in node["kids"]:
        y = place(kid, y, last)
    node["y"] = (node["kids"][0]["y"] + node["kids"][-1]["y"]) / 2
    return y + (GROUP if last else 0)


def walk(node):
    yield node
    for kid in node["kids"]:
        yield from walk(kid)


def draw(root, width, dark):
    colors, ink = (DARK, "#f1ede4") if dark else (LIGHT, "#1c1c1e")
    sides, height = {-1: [], 1: []}, {}
    for i, branch in enumerate(root["kids"]):
        branch["color"] = colors[i % len(colors)]
        sides[-1 if branch["text"].startswith(LEFT) else 1].append(branch)
    for side, branches in sides.items():
        y = 0
        for b in branches:
            y = place(b, y, True) + BRANCH
        height[side] = y - BRANCH
    total = max(height.values())
    links, boxes, xs = [], [], []

    def lay(node, x, side, level, color, dy):
        w = width[node["text"]] + 44
        left = x if side > 0 else x - w
        y = node["y"] + dy
        boxes.append(f'<rect x="{left}" y="{y - HEIGHT / 2}" width="{w}" height="{HEIGHT}" rx="5" fill="{color[0]}"/>'
                     f'<rect x="{left}" y="{y + HEIGHT / 2 - 4}" width="{w}" height="4" fill="{color[1]}"/>'
                     f'<text x="{left + w / 2}" y="{y + 9}" text-anchor="middle" fill="{ink}">{html.escape(node["text"])}</text>')
        xs.extend((left, left + w))
        end = x + side * w
        for kid in node["kids"]:
            to, ky = end + side * GAP[level], kid["y"] + dy
            mid = (end + to) / 2
            links.append(f'<path d="M{end} {y}C{mid} {y} {mid} {ky} {to} {ky}" stroke="{color[0]}" stroke-width="{8 - 2 * level}"/>')
            lay(kid, to, side, level + 1, color, dy)

    center = total / 2
    for side, branches in sides.items():
        for b in branches:
            dy = (total - height[side]) / 2
            x, y = side * (64 + GAP[0]), b["y"] + dy
            links.append(f'<path d="M{side * 60} {center}C{side * 150} {center} {side * 150} {y} {x} {y}" stroke="{b["color"][0]}" stroke-width="12"/>')
            lay(b, x, side, 1, b["color"], dy)
    x0, w = min(xs) - 60, max(xs) - min(xs) + 120
    core = ("#e0ae45", "#1c1c1e") if dark else ("#1c1c1e", "#ffffff")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{total + 80}" viewBox="{x0} -60 {w} {total + 80}" style="font:{FONT}">'
            f'<rect x="{x0}" y="-60" width="{w}" height="{total + 80}" fill="{"#0d1117" if dark else "#ffffff"}"/>'
            f'<g fill="none">{"".join(links)}</g>{"".join(boxes)}'
            f'<circle cy="{center}" r="64" fill="{core[0]}"/><text y="{center + 9}" text-anchor="middle" fill="{core[1]}">{root["text"]}</text></svg>')


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    root = tree()
    width = page.evaluate("""([font, list]) => { const c = document.createElement('canvas').getContext('2d'); c.font = font;
        return Object.fromEntries(list.map(t => [t, Math.ceil(c.measureText(t).width)])) }""",
                          [FONT, [n["text"] for n in walk(root)]])
    for name, dark in (("思维导图.png", False), ("思维导图_dark.png", True)):
        page.set_content(f"<style>body{{margin:0}}svg{{display:block}}</style>{draw(root, width, dark)}")
        page.locator("svg").screenshot(path=str(ROOT / name))
        # 图里只有色块和字，256 色足够，文件能小三分之二。
        Image.open(ROOT / name).convert("RGB").quantize(256, dither=0).save(ROOT / name, optimize=True)
        print(name, page.locator("svg").bounding_box())
    browser.close()
