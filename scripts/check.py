#!/usr/bin/env python3
"""检查这个仓库。只用 Python 标准库，在仓库里任何位置都能跑。

    python3 scripts/check.py                 全部检查，有错误时退出码是 1
    python3 scripts/check.py --json          同样的结果，输出 JSON
    python3 scripts/check.py --only 原话     只跑一项，可以写多次

原话逐字核对，只忽略标点、空格和大小写。跳过的地方要写省略号，省略号隔开的每一段分别去全文里找。
精华是转述，没法逐句核对，只查引号里的字和时间点。
外站链接由 GitHub Actions 里的 lychee 查，这里只查仓库里面的东西。
"""
import argparse
import difflib
import json
import posixpath
import re
import subprocess
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
REPO = "wousp112/awesome-justin-sun-ideas-to-ai-howto"

# 视频编号对应的全文。加新访谈时在这里加一行。
TRANSCRIPTS = {
    "0Z-vhBvBmUY": "邵艾伦/全文.md",
    "o9Jn__LGGI4": "金明/全文.md",
    "lFnc_92IeEI": "金明/下半场全文.md",
    "Iwz8DRbwtR8": "Kevin/全文.md",
}
INTERVIEWS = ["邵艾伦", "金明", "Kevin"]

# 全文只标了每条发言的开头，按位置估出来的时间个别会差十几秒。估不准的几句照音频或逐字字幕核过，开口的秒数记在这里。
# 同样的字在别处也说过的，只认离这个秒数 60 秒以内的那一处，别处照位置估。
HEARD = {
    ("0Z-vhBvBmUY", "全部 AI 化"): 400,
    ("0Z-vhBvBmUY", "我在北京买了房"): 5242,
    ("0Z-vhBvBmUY", "我觉得是以创造为主吧"): 15347,
    ("0Z-vhBvBmUY", "不要作决定，看 100 套房"): 2419,
    ("0Z-vhBvBmUY", "探完图再做决定"): 2716,
    ("0Z-vhBvBmUY", "AI 只能读得懂机器读得懂的东西"): 5613,
    ("lFnc_92IeEI", "我作为一个后来者"): 535,
    ("lFnc_92IeEI", "我把巴菲特、特朗普、马斯克完美吸收了"): 536,
    ("lFnc_92IeEI", "我呢，准备锻炼的时候"): 2017,
    ("lFnc_92IeEI", "我一年时间我想降到 20 以下"): 2029,
    ("lFnc_92IeEI", "一年后我会在那网上发那照片"): 2082,
    ("Iwz8DRbwtR8", "Our team has a very important mission"): 3892,
    ("Iwz8DRbwtR8", "我们团队有一项很重要的任务"): 3892,
}

YT = re.compile(
    r"\[([^\[\]]*?)((?:\d{1,2}:)?\d{1,2}:\d{2})\]"
    r"\((https://(?:www\.youtube\.com/watch\?v=|youtu\.be/)([\w-]{11})[?&]t=(\d+)s?)\)"
)
UTTERANCE = re.compile(r'^(?:<a id="[^"]+"></a>)?\[(\d\d):(\d\d):(\d\d)\]\s*([^：]{1,20})：\s*(.*)$')
QUOTED = re.compile(r"「([^「」]+)」|“([^“”]+)”|\"([^\"]+)\"")
SPEAKERS = "孙宇晨|邵艾伦|金明|Kevin|Justin Sun"
HOST = {"Justin Sun": "孙宇晨"}
BEFORE, WAIT, AFTER = 5, 15, 120  # 引文第一句允许比标的时间早几秒、晚几秒，后面几句允许晚几秒
HEARD_RANGE = 60  # HEARD 里的秒数只作用在估出来相差不到这么多秒的那一处

problems = []


def report(check, path, line, message, **extra):
    problems.append(dict(check=check, file=path, line=line, message=message, **extra))


@lru_cache(None)
def tracked():
    out = subprocess.run(
        ["git", "-c", "core.quotepath=off", "ls-files", "-co", "--exclude-standard"],
        cwd=ROOT, capture_output=True, encoding="utf-8", check=True).stdout
    return [p for p in out.splitlines() if (ROOT / p).is_file()]


@lru_cache(None)
def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def markdown():
    return [p for p in tracked() if p.endswith(".md")]


def is_transcript(path):
    return path in TRANSCRIPTS.values()


def is_highlights(path):
    return re.search(r"/.*精华\.md$", path)  # 根目录的 精华.md 只是跳转页


@lru_cache(None)
def guides():
    """第 1 到第 5 章的教程，不含章首页和小结。"""
    return [p for p in markdown()
            if re.match(r"第[1-9]章/", p) and Path(p).name not in ("README.md", "小结.md")]


def seconds(text):
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def clock(value):
    return f"{value // 3600:02d}:{value // 60 % 60:02d}:{value % 60:02d}"


@lru_cache(None)
def visible(path):
    """按行返回正文，代码块里的行换成空行，行号不变。"""
    lines, fence = [], None
    for line in read(path).split("\n"):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            if mark and mark[1].startswith(fence):
                fence = None
            lines.append("")
        elif mark:
            fence = mark[1]
            lines.append("")
        else:
            lines.append(line)
    return lines


# ---------- 原话 ----------

def plain(text):
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"<[^>]+>|\[(?:原话)?听不清\]", "", text)
    return "".join(c for c in text if c.isalnum())


class Transcript:
    """把一份全文拼成一长串只剩字的文本，并记住每个位置是谁在几点说的。"""

    def __init__(self, path):
        self.rows = []
        for line in read(path).split("\n"):
            m = UTTERANCE.match(line)
            if m:
                h, mi, s, who, said = m.groups()
                self.rows.append(dict(t=int(h) * 3600 + int(mi) * 60 + int(s), who=who.strip(), said=said, zh=""))
            elif self.rows and line.startswith("译："):
                self.rows[-1]["zh"] += line[2:]
            elif self.rows and line.strip() and not re.match(r"[#>|<]|（", line):
                self.rows[-1]["said"] += line
        self.text, self.at, self.start = {}, {}, {}
        for key in ("said", "zh"):
            text, at, self.start[key] = [], [], []
            for i, row in enumerate(self.rows):
                part = plain(row[key])
                self.start[key].append((len(at), len(part)))
                text.append(part)
                at += [i] * len(part)
            self.text[key], self.at[key] = "".join(text), at

    def end(self, i):
        later = [r["t"] for r in self.rows[i + 1:i + 6] if r["t"] > self.rows[i]["t"]]
        return later[0] if later else self.rows[i]["t"] + 60

    def find(self, segment):
        """返回这段话出现的所有位置：从第几条发言到第几条，以及在哪个字上。"""
        hits = []
        for key in ("said", "zh"):
            start = self.text[key].find(segment)
            while start >= 0:
                at = self.at[key]
                hits.append((at[start], at[start + len(segment) - 1], (key, start)))
                start = self.text[key].find(segment, start + 1)
        return hits

    def spoken(self, hit):
        """估一估这段话是第几秒开口的：全文只标了每条发言的开头，按它在这条里的位置往后推。误差随发言变长而变大。"""
        first, _, (key, pos) = hit
        begin, size = self.start[key][first]
        length = self.end(first) - self.rows[first]["t"]
        return self.rows[first]["t"] + length * (pos - begin) / size, length / 20

    def nearest(self, segment, t):
        """找不到时，给出标注时间附近最像的一条发言。"""
        best, score = None, 0
        for row in self.rows:
            if t - 60 <= row["t"] <= t + 180:
                for key in ("said", "zh"):
                    blocks = difflib.SequenceMatcher(None, segment, plain(row[key]), False).get_matching_blocks()
                    got = sum(b.size for b in blocks if b.size > 1)
                    if got > score:
                        best, score = f"[{clock(row['t'])}] {row['who']}：{row[key]}", got
        return best or ""


@lru_cache(None)
def transcript(video):
    return Transcript(TRANSCRIPTS[video])


def check_quote(path, line, quote, video, t, who=None, lead=True):
    """核对一句引文。lead 表示它是这个时间点对着的第一句，点开链接很快就要听到。"""
    tr, last = transcript(video), None
    for seg in filter(None, map(plain, re.split(r"…+|\.{3,}", quote))):
        hits = tr.find(seg)
        if not hits:
            report("原话", path, line, f"全文里没有这句原话：{quote}",
                   segment=seg, transcript=tr.nearest(seg, t), marked=clock(t))
            return
        near = []
        heard = next((sec for (v, words), sec in HEARD.items() if v == video and seg.startswith(plain(words))), None)

        def spoken(hit):
            at, slack = tr.spoken(hit)
            return (heard, 0) if heard and abs(at - heard) <= HEARD_RANGE else (at, slack)

        for hit in hits:
            at, slack = spoken(hit)
            if t - BEFORE - slack <= at <= t + slack + (WAIT if lead else AFTER):
                near.append(hit)
        if not near:
            at = round(min((spoken(h)[0] for h in hits), key=lambda x: abs(x - t)))
            report("原话", path, line, f"时间点不对，标的是 {clock(t)}，这句大约在 {clock(at)} 才说到：{quote}",
                   segment=seg, transcript=tr.nearest(seg, at), marked=clock(t), actual=clock(at))
            return
        if who and not any(who in tr.rows[a]["who"] for a, _, _ in near):
            report("原话", path, line, f"说话人不对，标的是{who}，全文里是{tr.rows[near[0][0]]['who']}：{quote}",
                   segment=seg, transcript=tr.nearest(seg, t), marked=clock(t))
            return
        after = [c for _, _, c in near if last is None or c[0] != last[0] or c > last]
        if not after:
            report("原话", path, line, f"省略号前后的顺序和全文里相反：{quote}",
                   segment=seg, transcript=tr.nearest(seg, t), marked=clock(t))
            return
        last, lead = min(after), False


def cited(line, start, link):
    """一个时间点前面属于它的引文：从引号到链接中间没有断句。隔了一句的引号只是普通用词。"""
    quotes = list(QUOTED.finditer(line, start, link))
    for i, q in enumerate(quotes):
        between = QUOTED.sub("", line[q.end():link])
        if not re.search("[。！？]", between):
            return quotes[i:]
    return []


def check_quotes():
    counted = 0
    for path in markdown():
        if path == "CHANGELOG.md":
            continue
        english = path.startswith("en/") or path == "README.en.md"
        pending = []
        for n, line in enumerate(visible(path), 1):
            links = list(YT.finditer(line))
            for m in links:
                shown, video, t = seconds(m[2]), m[4], int(m[5])
                if video not in TRANSCRIPTS:
                    report("原话", path, n, f"这个视频没有对应的全文：{video}")
                elif shown != t:
                    report("原话", path, n, f"写的是 {m[2]}，链接跳到 {clock(t)}")
                elif not is_transcript(path):
                    rows = transcript(video).rows
                    if t > rows[-1]["t"] + 60:
                        report("原话", path, n, f"{m[2]} 超出了视频长度")
                    elif is_highlights(path) and all(r["t"] != t for r in rows):
                        report("原话", path, n, f"{m[2]} 不是全文里任何一条发言的开头")
            if is_transcript(path):
                continue
            if not line.startswith(">"):
                pending = []
            body = line.lstrip("> ").strip()
            links = [m for m in links if m[4] in TRANSCRIPTS]
            credit = links and re.match(rf"({SPEAKERS})(?:，|, )\[", body)
            if line.startswith(">") and credit:
                m = links[0]
                if not pending:
                    report("原话", path, n, "有署名和时间点，上面没有引文")
                for i, (qn, quote) in enumerate(pending):
                    counted += 1
                    if english:
                        continue
                    who = HOST.get(credit[1], credit[1])
                    check_quote(path, qn, quote, m[4], int(m[5]), who, lead=i == 0)
                pending = []
            elif line.startswith(">"):
                if body and not body.startswith("[!"):
                    pending.append((n, body.strip("「」“”\"")))
            elif links:
                before = 0
                for m in links:
                    quotes = cited(line, before, m.start())
                    before = m.end()
                    for i, q in enumerate(quotes):
                        counted += 1
                        if not english:
                            check_quote(path, n, next(filter(None, q.groups())), m[4], int(m[5]), lead=i == 0)
            elif is_highlights(path):
                # 时间点写在每条的最后一行，正文里引号括起来的词只要全文里有就行。
                folder = Path(path).parent.name
                name = "金明/下半场全文.md" if "下半场" in path else f"{folder}/全文.md"
                tr = transcript(next(v for v, p in TRANSCRIPTS.items() if p == name))
                for q in QUOTED.finditer(line):
                    counted += 1
                    text = next(filter(None, q.groups()))
                    if any(not tr.find(s) for s in map(plain, re.split("…+", text)) if s):
                        report("原话", path, n, f"引号里的字在全文里找不到：{text}")
        if english:
            check_english_times(path)
    return f"{counted} 处引文"


def check_english_times(path):
    """英文页的引文是译文，对不了字，就查时间点和中文页是不是同一个。"""
    zh = {"en/README.md": "前言.md", "README.en.md": "README.md"}.get(path)
    if not zh:
        m = re.search(r"\[中文\]\(\.\./([^)#]+)\)", read(path))
        if not m or not (ROOT / m[1]).is_file():
            report("原话", path, 1, "英文页开头没有指向中文页的链接")
            return
        zh = m[1]
    pages = read(zh) + (read("AGENT.md") if path == "README.en.md" else "")  # 首页的示例回答引的是 AGENT.md 里的原话
    known = {(m[4], m[5]) for m in YT.finditer(pages)}
    for n, line in enumerate(visible(path), 1):
        for m in YT.finditer(line):
            if (m[4], m[5]) not in known:
                report("原话", path, n, f"{m[2]} 这个时间点在 {zh} 里没有")


# ---------- 数字 ----------

CN = {c: i for i, c in enumerate("零一二三四五六七八九十")} | {"两": 2}
EN = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten".split())}


def number(text):
    text = text.lower().replace(",", "")
    return int(text) if text.isdigit() else CN.get(text, EN.get(text))


def check_counts():
    n = r"(\d+|[一二两三四五六七八九十])\s?"
    w = r"(\d+|one|two|three|four|five|six|seven|eight|nine|ten) "
    chapters = {p.split("/")[0] for p in guides()}
    en_pages = [p for p in markdown() if re.match(r"en/[1-9]", p)]
    zh_transcripts = sum("\n译：" not in read(p) for p in TRANSCRIPTS.values())
    rules = [
        (n + r"篇(?:照着|教程|都|AI)", len(guides()), "教程篇数"),
        (r"章\s?" + n + r"节", len(guides()), "教程篇数"),
        (n + r"份(?:带时间戳的?)?全文", len(TRANSCRIPTS), "全文份数"),
        (n + r"期长?访谈", len(INTERVIEWS), "访谈期数"),
        (r"分" + n + r"章", len(chapters), "章数"),
        (w + r"(?:AI how-tos|guides)\b", len(guides()), "教程篇数"),
        (w + r"Chinese transcripts", zh_transcripts, "中文全文份数"),
        (w + r"(?:interviews|transcripts)\b", None, "访谈期数或全文份数"),
        (w + r"chapters", len(chapters), "章数"),
    ]
    files = [p for p in markdown() if not is_transcript(p)
             and p not in ("CHANGELOG.md", "CONTRIBUTING.md")]
    for path in files:
        for i, line in enumerate(visible(path), 1):
            for pattern, want, what in rules:
                for m in re.finditer(pattern, line, re.I):
                    got = number(m[1])
                    if line[max(0, m.start() - 1):m.start()] in ("前", "第"):
                        continue
                    expect = want
                    if re.search(r"other $", line[:m.start()]):
                        expect = len(guides()) - len(en_pages)
                    if want is None:
                        if got in (len(INTERVIEWS), len(TRANSCRIPTS)):
                            continue
                        expect = len(INTERVIEWS)
                    if got != expect:
                        report("数字", path, i, f"{what}写的是 {m[1]}，实际是 {expect}：{m[0].strip()}")
            m = re.search(r"\[第 (\d) 章[^\]]*\]\([^)]*\)：(\d+) 节", line)
            if m:
                real = len([p for p in guides() if p.startswith(f"第{m[1]}章/")])
                if real != int(m[2]):
                    report("数字", path, i, f"第 {m[1]} 章写的是 {m[2]} 节，实际是 {real} 节")
            counts = [(m[1], posixpath.normpath(posixpath.join(posixpath.dirname(path), m[2]))) for m in re.finditer(r"\[精华 (\d+) 条\]\(([^)]*精华\.md)\)", line)]
            m = re.search(r"(\d+) 个观点", line)
            if m and is_highlights(path):
                counts.append((m[1], path))
            for got, highlights in counts:
                real = len(re.findall(r"^### ", read(highlights), re.M)) if highlights in tracked() else 0
                if real != int(got):
                    report("数字", path, i, f"{highlights} 写的是 {got} 条，实际是 {real} 条")
    folders = {p.split("/")[0] for p in TRANSCRIPTS.values()}
    if folders != set(INTERVIEWS):
        report("数字", "scripts/check.py", 1, "TRANSCRIPTS 和 INTERVIEWS 对不上")
    for p in markdown():
        if p.endswith("全文.md") and not is_transcript(p):
            report("数字", p, 1, "这份全文没有登记到 scripts/check.py 的 TRANSCRIPTS")
    return f"{len(guides())} 篇教程，{len(TRANSCRIPTS)} 份全文，{len(INTERVIEWS)} 期访谈"


# ---------- 链接和图片 ----------

@lru_cache(None)
def anchors(path):
    found, seen = set(re.findall(r'(?:id|name)="([^"]+)"', read(path))), {}
    for line in visible(path):
        m = re.match(r"\s{0,3}#{1,6}\s+(.*?)\s*#*$", line)
        if m:
            title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", m[1])
            title = re.sub(r"<[^>]+>|[`*]", "", title).strip().lower()
            slug = "".join("-" if c == " " else c for c in title
                           if c in " -_" or unicodedata.category(c)[0] in "LNM")
            k = seen.get(slug, 0)
            seen[slug] = k + 1
            found.add(f"{slug}-{k}" if k else slug)
    return found


def targets(line):
    line = re.sub(r"`[^`]*`", "", line)
    for m in re.finditer(r"\]\(\s*<?([^()\s<>]+(?:\([^()]*\))?[^()\s<>]*)>?(?:\s+\"[^\"]*\")?\s*\)", line):
        yield m[1]
    for m in re.finditer(r'(?:href|src)="([^"]+)"', line):
        yield m[1]
    for m in re.finditer(r'srcset="([^"]+)"', line):
        for part in m[1].split(", "):
            yield part.split()[0]


def check_links():
    files, used, total = set(tracked()), set(), 0
    folders = {d.as_posix() for f in files for d in Path(f).parents}
    for path in markdown():
        for n, line in enumerate(visible(path), 1):
            for raw in targets(line):
                total += 1
                target = unquote(raw)
                own = re.match(rf"https://(?:raw\.githubusercontent\.com/{REPO}|github\.com/{REPO}/(?:blob|tree|raw))"
                               r"/main/([^#?]+)(?:#(.*))?", target)
                form = re.match(rf"https://github\.com/{REPO}/issues/new\?template=([\w.-]+)", target)
                if form:
                    if f".github/ISSUE_TEMPLATE/{form[1]}" not in files:
                        report("链接", path, n, f"没有这个 issue 模板：{form[1]}")
                    continue
                if own:
                    dest, anchor = own[1], own[2]
                elif re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                else:
                    name, _, anchor = target.partition("#")
                    base = (ROOT / path).parent
                    dest = path if not name else None
                    if name:
                        try:
                            dest = (base / name).resolve().relative_to(ROOT).as_posix()
                        except ValueError:
                            report("链接", path, n, f"链接指到仓库外面了：{target}")
                            continue
                dest = dest.rstrip("/")
                if dest not in files and dest not in folders:
                    report("链接", path, n, f"打不开：{target}")
                    continue
                if path != dest:
                    used.add(dest)
                if anchor and dest.endswith(".md") and anchor.lower() not in {a.lower() for a in anchors(dest)}:
                    report("链接", path, n, f"锚点不存在：{target}")
    for f in files:
        if re.match(r"\.github/ISSUE_TEMPLATE/(?!config\.).*\.yml$", f):
            m = re.search(r"^name: *(.*)$", read(f), re.M)
            if not m or len(m[1].strip()) < 3:
                report("链接", f, 1, "issue 模板的 name 不到 3 个字，GitHub 会当成无效模板")
    images = [f for f in files if re.search(r"\.(png|jpe?g|gif|svg|webp)$", f, re.I)]
    for f in sorted(images):
        if f not in used:
            report("链接", f, 1, "这张图片没有任何地方用到")
    return f"{total} 个链接，{len(images)} 张图片"


# ---------- 教程结构 ----------

BLOCKS = [
    ("成品示例", r"## (?:做完是这样|一次实测复盘.*)$"),
    ("给 AI 的提示词", r"## 让 AI 帮你.{1,2}$"),
    ("手动步骤", r"## 一步步来$"),
    ("工具表", r"## 用什么工具$"),
]


def check_structure():
    for path in guides():
        lines = visible(path)
        if not any(l.startswith(">") and YT.search(l) for l in lines[:20]):
            report("结构", path, 1, "开头缺带时间点的原话")
        last = 0
        for name, pattern in BLOCKS:
            at = [i for i, l in enumerate(lines, 1) if re.match(pattern, l)]
            if len(at) != 1:
                report("结构", path, 1, f"{name}这一块应该有一个，现在有 {len(at)} 个")
                continue
            if at[0] < last:
                report("结构", path, at[0], f"{name}这一块的顺序不对")
            last = at[0]
            end = next((i for i, l in enumerate(lines, 1) if i > at[0] and re.match(r"## |---$", l)), len(lines))
            body = lines[at[0]:end - 1]
            if name == "给 AI 的提示词" and "```" not in "\n".join(read(path).split("\n")[at[0]:end]):
                report("结构", path, at[0], "这一块里没有能复制的提示词")
            if name == "手动步骤":
                # 有 ### 小标题的（比如 1.6 分国内和海外两条路），每个小标题下面各自从 1 编号。
                routes = [[]]
                for l in body:
                    if l.startswith("### "):
                        routes.append([])
                    elif m := re.match(r"(\d+)\. ", l):
                        routes[-1].append(int(m[1]))
                routes = [r for r in routes if r]
                if not routes or any(r != list(range(1, len(r) + 1)) for r in routes):
                    report("结构", path, at[0], f"步骤编号不连续：{routes}")
            if name == "工具表" and not any(l.startswith("|") for l in body):
                report("结构", path, at[0], "这一块里没有表格")
    return f"{len(guides())} 篇教程"


# ---------- 目录和导航 ----------

LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def book():
    """照前言的目录读出全书的顺序。"""
    pages, inside = [], False
    for n, line in enumerate(visible("前言.md"), 1):
        if line.startswith("## "):
            inside = line == "## 目录"
        m = inside and re.match(r"\s*- \[((?:\d\.\d|第 \d 章)[^\]]*)\]\(([^)]+)\)$", line)
        if m:
            pages.append((m[1], m[2], n))
    return pages


def norm(text):
    return re.sub(r"\s+", " ", text.replace("　", " ")).strip()


def check_nav():
    pages = book()
    listed = [p for _, p, _ in pages]
    expected = {p for p in markdown() if re.match(r"第\d章/", p)}
    for p in sorted(expected - set(listed)):
        report("目录", "前言.md", 1, f"目录里没有 {p}")
    for title, path, n in pages:
        if path not in expected:
            report("目录", "前言.md", n, f"目录指向不存在的文件：{path}")
            continue
        head = re.sub("^# ", "", read(path).split("\n")[0])
        if norm(head) != norm(title):
            report("目录", path, 1, f"标题是“{norm(head)}”，前言目录写的是“{norm(title)}”")
    # 章首页的表要和前言目录逐行一致。
    for title, path, _ in pages:
        if not path.endswith("README.md") or path not in expected:
            continue
        folder = path.split("/")[0]
        want = [(t.split(" ", 1)[0], norm(t.split(" ", 1)[1]), Path(p).name)
                for t, p, _ in pages if p.startswith(folder + "/") and p != path]
        got = []
        for n, line in enumerate(visible(path), 1):
            m = re.match(r"\| (\d\.\d) \| \[([^\]]+)\]\(([^)]+)\)", line)
            if m:
                got.append((m[1], norm(m[2]), m[3]))
                if got[-1] not in want:
                    report("目录", path, n, f"这一行和前言目录对不上：{' '.join(got[-1][:2])}")
        for item in want:
            if item not in got:
                report("目录", path, 1, f"章目录里没有 {item[0]} {item[1]}")
        if sorted(got) == sorted(want) and got != want:
            report("目录", path, 1, "章目录的顺序和前言不一样")
    # 每页底部的上一篇、下一篇。
    chain = [("目录", "前言.md#目录", 0)] + pages
    for i, (title, path, _) in enumerate(chain):
        file = path.split("#")[0]
        if file not in tracked():
            continue
        nav = [(n, l) for n, l in enumerate(visible(file), 1) if '<p align="center">' in l and "目录</a>" in l]
        if not nav:
            report("目录", file, 1, "页面底部没有导航")
            continue
        n, line = nav[-1]
        links = {}
        for href, text in re.findall(r'<a href="([^"]+)">([^<]+)</a>', line):
            key = "上一篇" if text.startswith("←") else "下一篇" if text.endswith("→") else "目录"
            name, _, frag = unquote(href).partition("#")
            dest = ((ROOT / file).parent / name).resolve().relative_to(ROOT).as_posix()
            links[key] = (dest, norm(text.strip("← →")))
        for key, j in (("上一篇", i - 1), ("下一篇", i + 1)):
            want = chain[j] if 0 < j < len(chain) else None
            got = links.get(key)
            if want is None:
                if got and key == "下一篇" and got[0].startswith("第"):
                    report("目录", file, n, f"{key}多出来了：{got[1]}")
                continue
            if not got:
                report("目录", file, n, f"{key}缺了，应该是 {norm(want[0])}")
            elif got[0] != want[1] or got[1] != norm(want[0]):
                report("目录", file, n, f"{key}写的是“{got[1]}”（{got[0]}），应该是“{norm(want[0])}”（{want[1]}）")
    return f"{len(pages)} 页"


# ---------- 写法 ----------

BANNED = ["；", "——", r"不是[^，。！？]{0,20}而是", "值得注意", "说白了", r"\*\*"]


def check_wording():
    files = [p for p in markdown() if not is_transcript(p) and p != "CONTRIBUTING.md"]
    for path in files:
        for n, line in enumerate(visible(path), 1):
            # 代码和逐字引文不改字，不查。
            if line.startswith(">"):
                continue
            line = re.sub(r"`[^`]*`", "", line)
            if YT.search(line):
                line = QUOTED.sub("", line)
            for pattern in BANNED:
                m = re.search(pattern, line)
                if m:
                    report("写法", path, n, f"用了 CONTRIBUTING.md 里说不用的写法：{m[0]}")
    return f"{len(files)} 个文件"


def check_skill():
    skill = read("skills/justin-sun-ideas/SKILL.md")
    m = re.match(r"---\n(.*?)\n---\n\n?(.*)", skill, re.S)
    if not m:
        report("skill", "skills/justin-sun-ideas/SKILL.md", 1, "开头没有 name 和 description")
        return ""
    for key in ("name", "description"):
        if not re.search(rf"^{key}: *\S", m[1], re.M):
            report("skill", "skills/justin-sun-ideas/SKILL.md", 1, f"开头缺 {key}")
    if not re.search(r"^name: *justin-sun-ideas$", m[1], re.M):
        report("skill", "skills/justin-sun-ideas/SKILL.md", 2, "name 要和文件夹名一样")
    if m[2] != read("AGENT.md"):
        a, b = m[2].split("\n"), read("AGENT.md").split("\n")
        n = next((i for i, (x, y) in enumerate(zip(a, b), 1) if x != y), min(len(a), len(b)))
        report("skill", "AGENT.md", n, "和 SKILL.md 的正文不一样，改了一个要同步另一个")
    # 给英文读者的教程名单，要和 en/ 里的文件一致。
    lines = read("AGENT.md").split("\n")
    at = next((i for i, l in enumerate(lines, 1) if "有英文版的给英文链接" in l), 0)
    if not at:
        report("skill", "AGENT.md", 1, "没有英文教程的名单")
        return ""
    listed = set(re.findall(rf"{REPO}/blob/main/(en/[^)#]+\.md)", lines[at - 1]))
    pages = {p for p in markdown() if re.match(r"en/\d", p)}
    for p in sorted(pages - listed):
        report("skill", "AGENT.md", at, f"英文教程的名单里漏了 {p}")
    for p in sorted(listed - pages):
        report("skill", "AGENT.md", at, f"英文教程的名单里有 {p}，仓库里没有这个文件")
    return ""


CHECKS = {
    "原话": check_quotes, "数字": check_counts, "链接": check_links, "结构": check_structure,
    "目录": check_nav, "写法": check_wording, "skill": check_skill,
}


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # Windows 的终端默认编码印不全中文
    parser = argparse.ArgumentParser(description="检查这个仓库")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--only", action="append", choices=list(CHECKS), help="只跑这一项")
    args = parser.parse_args()
    summary = {}
    for name, run in CHECKS.items():
        if not args.only or name in args.only:
            note = run()
            summary[name] = dict(problems=sum(p["check"] == name for p in problems), scope=note)
    failed = bool(problems)
    if args.json:
        print(json.dumps(dict(ok=not failed, checks=summary, problems=problems), ensure_ascii=False, indent=2))
    else:
        for p in problems:
            print(f"{p['file']}:{p['line']}  [{p['check']}] {p['message']}")
            if p.get("transcript"):
                print(f"    全文：{p['transcript'][:300]}")
        if problems:
            print()
        for name, s in summary.items():
            print(f"{'没过' if s['problems'] else '通过'}  {name}  {s['problems']} 个问题" + (f"，查了 {s['scope']}" if s["scope"] else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
