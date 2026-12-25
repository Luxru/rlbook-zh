#!/usr/bin/env python3
"""Convert the Chinese LaTeX book (front/*.tex, chapters/*.tex, refs.bib) into VitePress Markdown pages."""
from __future__ import annotations

import json
import pathlib
import re
from dataclasses import dataclass, field

ROOT = pathlib.Path(__file__).resolve().parents[2]
WEB_SRC = ROOT / "web" / "src"
DATA_DIR = WEB_SRC / ".vitepress" / "theme" / "data"

BOOK_PAGES = [
    ("preface", ROOT / "front" / "preface.tex", "前言", None, False),
    ("overview", ROOT / "front" / "overview.tex", "本书概览", None, False),
    ("ch01", ROOT / "chapters" / "ch01.tex", "第 1 章 基本概念", "1", False),
    ("ch02", ROOT / "chapters" / "ch02.tex", "第 2 章 状态值与贝尔曼方程", "2", False),
    ("ch03", ROOT / "chapters" / "ch03.tex", "第 3 章 最优状态值与贝尔曼最优方程", "3", False),
    ("ch04", ROOT / "chapters" / "ch04.tex", "第 4 章 值迭代与策略迭代", "4", False),
    ("ch05", ROOT / "chapters" / "ch05.tex", "第 5 章 蒙特卡洛方法", "5", False),
    ("ch06", ROOT / "chapters" / "ch06.tex", "第 6 章 随机近似", "6", False),
    ("ch07", ROOT / "chapters" / "ch07.tex", "第 7 章 时序差分方法", "7", False),
    ("ch08", ROOT / "chapters" / "ch08.tex", "第 8 章 值函数方法", "8", False),
    ("ch09", ROOT / "chapters" / "ch09.tex", "第 9 章 策略梯度方法", "9", False),
    ("ch10", ROOT / "chapters" / "ch10.tex", "第 10 章 演员-评论家方法", "10", False),
    ("appA", ROOT / "chapters" / "appA.tex", "附录 A 概率论预备知识", "A", True),
    ("appB", ROOT / "chapters" / "appB.tex", "附录 B 测度论概率", "B", True),
    ("appC", ROOT / "chapters" / "appC.tex", "附录 C 序列的收敛性", "C", True),
    ("appD", ROOT / "chapters" / "appD.tex", "附录 D 梯度下降预备知识", "D", True),
    ("symbols", ROOT / "front" / "symbols.tex", "符号表", None, False),
]

MATH_MACROS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\\states(?![a-zA-Z])"), r"\\mathcal{S}"),
    (re.compile(r"\\actions(?![a-zA-Z])"), r"\\mathcal{A}"),
    (re.compile(r"\\rewards(?![a-zA-Z])"), r"\\mathcal{R}"),
    (re.compile(r"\\E(?![a-zA-Z])"), r"\\mathbb{E}"),
    (re.compile(r"\\rb(?![a-zA-Z])"), r"r_{\\mathrm{boundary}}"),
    (re.compile(r"\\rf(?![a-zA-Z])"), r"r_{\\mathrm{forbidden}}"),
    (re.compile(r"\\rt(?![a-zA-Z])"), r"r_{\\mathrm{target}}"),
    (re.compile(r"\\ro(?![a-zA-Z])"), r"r_{\\mathrm{other}}"),
    (re.compile(r"\\ret(?![a-zA-Z])"), r"\\mathrm{return}"),
    (re.compile(r"\\discount(?![a-zA-Z])"), r"\\gamma"),
    (re.compile(r"\\argmax(?![a-zA-Z])"), r"\\operatorname*{arg\\,max}"),
    (re.compile(r"\\coloneqq(?![a-zA-Z])"), r"\\mathrel{:=}"),
    (re.compile(r"\\bm(?![a-zA-Z])"), r"\\boldsymbol"),
    # Ensure \mathbb R -> \mathbb{R} (MathJax prefers braces cleanly)
    (re.compile(r"\\mathbb\s+([A-Za-z])"), r"\\mathbb{\1}"),
    # KaTeX does not support @{...} in array column specs
    (re.compile(r"\\begin\{array\}\{r@\{\\quad\}l\}"), r"\\begin{array}{rl}"),
]

THEOREM_LABELS = {
    "theorem": "定理",
    "lemma": "引理",
    "definition": "定义",
    "proposition": "命题",
    "corollary": "推论",
    "example": "例",
    "remark": "注",
}

# Curated canonical RL & math concepts (filters out non-definition emphatic \term{} uses)
CURATED_CONCEPTS = {
    # Ch 1
    "智能体", "状态", "状态空间", "动作", "动作空间", "状态转移", "策略",
    "奖励", "即时奖励", "轨迹", "回报", "折扣回报", "折扣率", "回合",
    "回合制任务", "持续性任务", "终止状态", "吸收状态", "马尔可夫决策过程",
    "马尔可夫性质", "模型", "平稳策略", "非平稳策略",
    # Ch 2
    "状态值", "状态值函数", "贝尔曼方程", "策略评估", "动作值", "自举",
    # Ch 3
    "最优策略", "最优状态值", "贝尔曼最优方程", "压缩映射", "不动点", "柯西序列",
    # Ch 4
    "动态规划", "值迭代", "策略迭代", "截断策略迭代", "广义策略迭代", "策略更新", "值更新", "策略改进",
    # Ch 5
    "无模型", "蒙特卡洛", "大数定律", "探索", "利用", "首次访问", "每次访问", "稀疏奖励",
    # Ch 6
    "随机近似", "随机梯度下降", "随机梯度", "小批量梯度下降", "批量梯度下降", "几乎必然", "几乎必然收敛",
    # Ch 7
    "时序差分", "贝尔曼期望方程", "TD 目标", "TD 误差", "新息", "在策略", "离策略",
    # Ch 8
    "值函数", "函数近似器", "特征向量", "线性函数近似", "极限分布", "平稳分布",
    "不可约", "正则", "经验回放", "目标网络", "深度 Q 学习",
    # Ch 9
    "平均状态值", "平均单步奖励", "平均奖励", "策略梯度", "REINFORCE", "蒙特卡洛策略梯度",
    # Ch 10
    "演员-评论家", "评论家", "演员", "Q 演员-评论家", "优势演员-评论家",
    "基线", "优势函数", "重要性采样", "确定性策略梯度",
    # Appendices
    "全概率公式", "相互独立", "方差", "协方差", "协方差矩阵",
    "概率三元组", "样本空间", "事件空间", "概率测度", "$\\sigma$-代数",
    "指示函数", "随机变量", "鞅", "滤波", "下鞅", "上鞅", "拟鞅",
    "凸集", "凸函数", "强凸", "严格凸", "步长", "学习率",
}


def strip_comments(tex: str) -> str:
    """Remove unescaped LaTeX % comments line by line."""
    out = []
    for line in tex.splitlines():
        i = 0
        while i < len(line):
            if line[i] == "%" and (i == 0 or line[i - 1] != "\\"):
                # check consecutive backslashes
                bs = 0
                j = i - 1
                while j >= 0 and line[j] == "\\":
                    bs += 1
                    j -= 1
                if bs % 2 == 0:
                    line = line[:i]
                    break
            i += 1
        out.append(line)
    return "\n".join(out)


def read_balanced(s: str, pos: int, open_ch: str = "{", close_ch: str = "}") -> tuple[str, int]:
    """Read balanced {...} or [...] starting at pos (which must point to open_ch)."""
    assert pos < len(s) and s[pos] == open_ch, f"Expected {open_ch} at {pos}: {s[pos:pos+30]!r}"
    depth = 0
    i = pos
    while i < len(s):
        ch = s[i]
        if ch == "\\" and i + 1 < len(s):
            i += 2
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return s[pos + 1 : i], i + 1
        i += 1
    raise ValueError(f"Unbalanced {open_ch}{close_ch} starting at {pos}: {s[pos:pos+60]!r}")


def find_env_end(s: str, start_after_begin: int, env_name: str) -> tuple[str, int]:
    """Find matching \\end{env_name}, handling nested environments of the same name."""
    begin_pat = re.compile(r"\\begin\{" + re.escape(env_name) + r"\}")
    end_pat = re.compile(r"\\end\{" + re.escape(env_name) + r"\}")
    depth = 1
    i = start_after_begin
    while i < len(s):
        mb = begin_pat.search(s, i)
        me = end_pat.search(s, i)
        if me is None:
            raise ValueError(f"Missing \\end{{{env_name}}} near {s[start_after_begin:start_after_begin+80]!r}")
        if mb is not None and mb.start() < me.start():
            depth += 1
            i = mb.end()
        else:
            depth -= 1
            if depth == 0:
                return s[start_after_begin : me.start()], me.end()
            i = me.end()
    raise ValueError(f"Unclosed environment {env_name}")


def slugify_label(label: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", label).strip("-")


def expand_math_macros(math: str) -> str:
    for pat, repl in MATH_MACROS:
        math = pat.sub(repl, math)
    return math


def parse_bibtex(bib_path: pathlib.Path) -> list[dict[str, str | int]]:
    """Parse refs.bib (ref1..ref108) into structured dicts in file order."""
    raw = bib_path.read_text(encoding="utf-8")
    entries: list[dict[str, str | int]] = []
    pos = 0
    entry_re = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,")
    while True:
        m = entry_re.search(raw, pos)
        if not m:
            break
        etype = m.group(1).lower()
        key = m.group(2).strip()
        # Find closing } of entry
        body, end_pos = read_balanced(raw, raw.index("{", m.start()), "{", "}")
        # Strip key + comma from body
        comma_idx = body.index(",")
        fields_str = body[comma_idx + 1 :]
        fields: dict[str, str] = {}
        fpos = 0
        field_re = re.compile(r"(\w+)\s*=\s*")
        while fpos < len(fields_str):
            fm = field_re.search(fields_str, fpos)
            if not fm:
                break
            fname = fm.group(1).lower()
            vpos = fm.end()
            while vpos < len(fields_str) and fields_str[vpos].isspace():
                vpos += 1
            if vpos >= len(fields_str):
                break
            if fields_str[vpos] == "{":
                val, fpos = read_balanced(fields_str, vpos, "{", "}")
            elif fields_str[vpos] == '"':
                endq = fields_str.index('"', vpos + 1)
                val = fields_str[vpos + 1 : endq]
                fpos = endq + 1
            else:
                mval = re.match(r"[^,\n}]+", fields_str[vpos:])
                val = mval.group(0).strip() if mval else ""
                fpos = vpos + len(val)
            # Clean BibTeX braces & escapes
            val = re.sub(r"\s+", " ", val).strip()
            val = val.replace(r"\&", "&").replace(r"\_", "_").replace("--", "–")
            val = val.replace("{", "").replace("}", "")
            fields[fname] = val

        num_m = re.match(r"ref(\d+)$", key)
        num = int(num_m.group(1)) if num_m else len(entries) + 1
        entries.append({"key": key, "num": num, "type": etype, **fields})
        pos = end_pos
    return entries


def format_authors(author_str: str) -> str:
    if not author_str:
        return ""
    parts = [a.strip() for a in re.split(r"\s+and\s+", author_str) if a.strip()]
    formatted = []
    for p in parts:
        if "," in p:
            last, first = [x.strip() for x in p.split(",", 1)]
            formatted.append(f"{first} {last}".strip())
        else:
            formatted.append(p)
    if len(formatted) == 1:
        return formatted[0]
    if len(formatted) == 2:
        return f"{formatted[0]} and {formatted[1]}"
    return ", ".join(formatted[:-1]) + f", and {formatted[-1]}"


def format_bib_entry(e: dict[str, str | int]) -> str:
    pieces = []
    author = format_authors(str(e.get("author", "")))
    if author:
        pieces.append(author + ".")
    title = str(e.get("title", ""))
    if title:
        if e.get("type") == "book":
            pieces.append(f"*{title}*.")
        else:
            pieces.append(f"“{title}.”")
    venue_parts = []
    if e.get("journal"):
        v = f"*{e['journal']}*"
        if e.get("volume"):
            v += f", vol. {e['volume']}"
        if e.get("number"):
            v += f", no. {e['number']}"
        if e.get("pages"):
            v += f", pp. {e['pages']}"
        venue_parts.append(v)
    elif e.get("booktitle"):
        v = f"In *{e['booktitle']}*"
        if e.get("volume"):
            v += f", vol. {e['volume']}"
        if e.get("pages"):
            v += f", pp. {e['pages']}"
        venue_parts.append(v)
    elif e.get("publisher"):
        v = str(e["publisher"])
        if e.get("edition"):
            v = f"{e['edition']} ed., {v}"
        venue_parts.append(v)
    elif e.get("school"):
        v = f"PhD thesis, {e['school']}"
        venue_parts.append(v)
    if e.get("note"):
        venue_parts.append(str(e["note"]))
    if e.get("year"):
        venue_parts.append(str(e["year"]))
    if venue_parts:
        pieces.append(", ".join(venue_parts) + ".")
    if e.get("url"):
        pieces.append(f"<{e['url']}>")
    return " ".join(pieces)


@dataclass
class LabelInfo:
    page: str
    anchor: str
    display: str
    kind: str


@dataclass
class GlobalIndex:
    labels: dict[str, LabelInfo] = field(default_factory=dict)
    refs_by_key: dict[str, dict[str, str | int]] = field(default_factory=dict)
    boxes: dict[str, tuple[str, str]] = field(default_factory=dict)
    algos: list[dict[str, str]] = field(default_factory=list)
    theorems: list[dict[str, str]] = field(default_factory=list)
    concepts: list[dict[str, str]] = field(default_factory=list)
    seen_concepts: set[str] = field(default_factory=set)
    algo_id_counts: dict[str, int] = field(default_factory=dict)


def build_label_index(bib_entries: list[dict[str, str | int]]) -> GlobalIndex:
    """Pass 1: walk all TeX files to compute exact numbering and page/anchor targets for every \\label."""
    idx = GlobalIndex()
    for e in bib_entries:
        idx.refs_by_key[str(e["key"])] = e

    for slug, path, _title, chap_num, _is_app in BOOK_PAGES:
        tex = strip_comments(path.read_text(encoding="utf-8"))
        sec_cnt = 0
        subsec_cnt = 0
        fig_cnt = 0
        tab_cnt = 0
        thm_cnts = {k: 0 for k in THEOREM_LABELS}

        # Chapter label (e.g. \chapter{...}\label{app:A})
        m_chap = re.search(r"\\chapter\*?\{[^{}]*\}\s*\\label\{([^}]+)\}", tex)
        if m_chap and chap_num:
            lbl = m_chap.group(1)
            idx.labels[lbl] = LabelInfo(slug, "", chap_num, "chapter")

        # Index numbered advbox Boxes (Box X.Y / 框 X.Y / 方框 X.Y)
        for mb in re.finditer(r"\\begin\{advbox\}(.*?)\\end\{advbox\}", tex, re.S):
            head = mb.group(1).lstrip()
            head = re.sub(r"^\\small\s*", "", head)
            m_bnum = re.match(
                r"(?:\\textbf\{|\\begin\{proof\}\[(?:\\normalfont\\bfseries\s*)?)(?:方?框|Box)\s*([0-9A-Z]+\.[0-9]+)",
                head,
            )
            if m_bnum:
                bnum = m_bnum.group(1)
                idx.boxes[bnum] = (slug, f"box-{bnum.replace('.', '-')}")

        # Scan sequentially for sections, subsections, theorems, figures, tables, equations
        token_re = re.compile(
            r"\\section(\*?)\{|"
            r"\\subsection(\*?)\{|"
            r"\\begin\{(figure|table|equation|align|theorem|lemma|definition|proposition|corollary|example|remark)\}|"
            r"\\captionof\{figure\}\{"
        )
        pos = 0
        while True:
            m = token_re.search(tex, pos)
            if not m:
                break
            tok = m.group(0)
            if tok.startswith("\\section"):
                starred = m.group(1) == "*"
                _, end_p = read_balanced(tex, m.end() - 1)
                if not starred and chap_num:
                    sec_cnt += 1
                    subsec_cnt = 0
                    num_str = f"{chap_num}.{sec_cnt}"
                    ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                    if ml:
                        lbl = ml.group(1)
                        idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, "section")
                pos = end_p
            elif tok.startswith("\\subsection"):
                starred = m.group(2) == "*"
                _, end_p = read_balanced(tex, m.end() - 1)
                if not starred and chap_num:
                    subsec_cnt += 1
                    num_str = f"{chap_num}.{sec_cnt}.{subsec_cnt}"
                    ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                    if ml:
                        lbl = ml.group(1)
                        idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, "subsection")
                pos = end_p
            elif tok.startswith("\\captionof{figure}"):
                _, end_p = read_balanced(tex, m.end() - 1)
                fig_cnt += 1
                num_str = f"{chap_num}.{fig_cnt}" if chap_num else str(fig_cnt)
                ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                if ml:
                    lbl = ml.group(1)
                    idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, "figure")
                pos = end_p
            else:
                env = m.group(3)
                body, end_p = find_env_end(tex, m.end(), env)
                if env == "figure":
                    if "\\caption{" in body:
                        fig_cnt += 1
                        num_str = f"{chap_num}.{fig_cnt}" if chap_num else str(fig_cnt)
                        for ml in re.finditer(r"\\label\{([^}]+)\}", body):
                            lbl = ml.group(1)
                            idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, "figure")
                elif env == "table":
                    tab_cnt += 1
                    num_str = f"{chap_num}.{tab_cnt}" if chap_num else str(tab_cnt)
                    for ml in re.finditer(r"\\label\{([^}]+)\}", body):
                        lbl = ml.group(1)
                        idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, "table")
                elif env in ("equation", "align"):
                    # Match each \tag{T}\label{L} or \label{L}\tag{T}
                    tags = re.findall(r"\\tag\{([^}]+)\}", body)
                    lbls = re.findall(r"\\label\{([^}]+)\}", body)
                    for t, lbl in zip(tags, lbls):
                        idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), t.strip(), "equation")
                elif env in THEOREM_LABELS:
                    thm_cnts[env] += 1
                    num_str = f"{chap_num}.{thm_cnts[env]}" if chap_num else str(thm_cnts[env])
                    # Look for \label near beginning of body (skipping optional [title])
                    head = body.lstrip()
                    if head.startswith("["):
                        _, after_opt = read_balanced(head, 0, "[", "]")
                        head = head[after_opt:]
                    ml = re.match(r"\s*\\label\{([^}]+)\}", head)
                    if ml:
                        lbl = ml.group(1)
                        idx.labels[lbl] = LabelInfo(slug, slugify_label(lbl), num_str, env)
                    # Note: still descend inside theorem body in case it contains equations!
                    pos = m.end()
                    continue
                pos = end_p

    return idx


class PageConverter:
    def __init__(self, slug: str, page_title: str, chap_num: str | None, is_app: bool, index: GlobalIndex):
        self.slug = slug
        self.page_title = page_title
        self.chap_num = chap_num
        self.is_app = is_app
        self.index = index
        self.sec_cnt = 0
        self.subsec_cnt = 0
        self.fig_cnt = 0
        self.tab_cnt = 0
        self.thm_cnts = {k: 0 for k in THEOREM_LABELS}

    def _normalize_box_refs(self, text: str, linkify: bool = True) -> str:
        """Unify 方框 X.Y / 框 X.Y / Box X.Y -> Box X.Y (and linkify prose references outside math)."""
        box_pat = re.compile(r"(?<!\[)(?:方?框|Box)\s*([0-9A-Z]+\.[0-9]+)")

        def repl(m: re.Match[str]) -> str:
            bnum = m.group(1)
            if linkify and bnum in self.index.boxes:
                slug, anchor = self.index.boxes[bnum]
                return f"[Box {bnum}](/{slug}#{anchor})"
            return f"Box {bnum}"

        # Protect $...$ inline math spans so we don't touch anything inside math
        out: list[str] = []
        i = 0
        n = len(text)
        while i < n:
            if text[i] == "$":
                j = i + 1
                while j < n:
                    if text[j] == "\\" and j + 1 < n:
                        j += 2
                        continue
                    if text[j] == "$":
                        break
                    j += 1
                if j < n:
                    out.append(text[i : j + 1])
                    i = j + 1
                    continue
            # Scan prose until next $
            k = text.find("$", i)
            if k == -1:
                out.append(box_pat.sub(repl, text[i:]))
                break
            out.append(box_pat.sub(repl, text[i:k]))
            i = k
        return "".join(out)

    def convert_inline(self, text: str, linkify_boxes: bool = True) -> str:
        """Single-pass recursive inline LaTeX converter that handles math nested inside \\textbf{}/\\term{}."""
        if not text:
            return ""
        # Strip layout-only zero-arg commands ONLY outside math — handle them inline in the loop below!
        s = text
        out: list[str] = []
        i = 0
        n = len(s)
        while i < n:
            ch = s[i]
            # Inline math $...$
            if ch == "$":
                j = i + 1
                while j < n:
                    if s[j] == "\\" and j + 1 < n:
                        j += 2
                        continue
                    if s[j] == "$":
                        break
                    j += 1
                if j < n:
                    m_clean = expand_math_macros(s[i + 1 : j]).strip()
                    m_clean = re.sub(r"\s*\n\s*", " ", m_clean)
                    out.append(f"${m_clean}$")
                    i = j + 1
                    continue
                out.append("$")
                i += 1
                continue

            if ch == "\\":
                # Escaped punctuation
                if i + 1 < n and s[i + 1] in "%&_$#{}":
                    esc_ch = s[i + 1]
                    if esc_ch == "&":
                        out.append("&amp;")
                    elif esc_ch == "$":
                        out.append("$")
                    else:
                        out.append(esc_ch)
                    i += 2
                    continue
                # Line break \\
                if s[i : i + 2] == "\\\\":
                    j = i + 2
                    mopt = re.match(r"\[[^\]]*\]", s[j:])
                    if mopt:
                        j += mopt.end()
                    out.append("<br>")
                    i = j
                    continue
                # Space command "\ "
                if i + 1 < n and s[i + 1] == " ":
                    out.append(" ")
                    i += 2
                    continue

                mcmd = re.match(r"\\([a-zA-Z]+)", s[i:])
                if mcmd:
                    cmd = mcmd.group(1)
                    j = i + len(mcmd.group(0))
                    # Layout-only zero-arg commands
                    if cmd in (
                        "noindent", "small", "footnotesize", "normalsize",
                        "large", "Large", "LARGE", "Huge", "songb",
                        "normalfont", "bfseries", "medskip", "smallskip",
                        "bigskip", "clearpage", "newpage", "allowbreak",
                        "centering", "vfill", "mbox",
                    ):
                        if cmd == "mbox" and j < n and s[j] == "{":
                            arg, j = read_balanced(s, j)
                            out.append(self.convert_inline(arg))
                        i = j
                        continue
                    # Layout commands with arguments to discard
                    if cmd in ("vspace", "hspace", "captionsetup"):
                        if j < n and s[j] == "*":
                            j += 1
                        if j < n and s[j] == "{":
                            _, j = read_balanced(s, j)
                        i = j
                        continue
                    if cmd in ("renewcommand", "setlength", "providecommand", "markboth"):
                        for _ in range(2):
                            while j < n and s[j].isspace():
                                j += 1
                            if j < n and s[j] == "{":
                                _, j = read_balanced(s, j)
                        i = j
                        continue
                    if cmd == "addcontentsline":
                        for _ in range(3):
                            while j < n and s[j].isspace():
                                j += 1
                            if j < n and s[j] == "{":
                                _, j = read_balanced(s, j)
                        i = j
                        continue
                    if cmd == "quad":
                        out.append("　")
                        i = j
                        continue
                    if cmd == "qquad":
                        out.append("　　")
                        i = j
                        continue
                    if cmd == "par":
                        out.append("\n\n")
                        i = j
                        continue
                    if cmd == "texorpdfstring" and j < n and s[j] == "{":
                        arg1, j = read_balanced(s, j)
                        if j < n and s[j] == "{":
                            _, j = read_balanced(s, j)
                        out.append(self.convert_inline(arg1))
                        i = j
                        continue
                    if cmd == "term" and j < n and s[j] == "{":
                        arg, j = read_balanced(s, j)
                        norm_term = arg.strip().rstrip("：:")
                        rendered = self.convert_inline(arg)
                        if (
                            self.chap_num is not None
                            and norm_term in CURATED_CONCEPTS
                            and norm_term not in self.index.seen_concepts
                        ):
                            self.index.seen_concepts.add(norm_term)
                            cid = f"term-{len(self.index.concepts) + 1}"
                            self.index.concepts.append({
                                "id": cid,
                                "slug": self.slug,
                                "chap_title": self.page_title,
                                "label": self.convert_inline(norm_term),
                            })
                            out.append(f'<span class="term" id="{cid}">{rendered}</span>')
                        else:
                            out.append(f'<span class="term">{rendered}</span>')
                        i = j
                        continue
                    if cmd == "textbf" and j < n and s[j] == "{":
                        arg, j = read_balanced(s, j)
                        out.append(f"<strong>{self.convert_inline(arg)}</strong>")
                        i = j
                        continue
                    if cmd in ("textit", "emph") and j < n and s[j] == "{":
                        arg, j = read_balanced(s, j)
                        out.append(f"<em>{self.convert_inline(arg)}</em>")
                        i = j
                        continue
                    if cmd == "texttt" and j < n and s[j] == "{":
                        arg, j = read_balanced(s, j)
                        out.append(f"<code>{self._escape_html(arg)}</code>")
                        i = j
                        continue
                    if cmd == "url" and j < n and s[j] == "{":
                        arg, j = read_balanced(s, j)
                        out.append(f"<{arg.strip()}>")
                        i = j
                        continue
                    if cmd in ("eqref", "ref") and j < n and s[j] == "{":
                        key, j = read_balanced(s, j)
                        out.append(self._render_ref(key.strip(), is_eq=(cmd == "eqref")))
                        i = j
                        continue
                    if cmd == "cite":
                        note_str = ""
                        if j < n and s[j] == "[":
                            note_raw, j = read_balanced(s, j, "[", "]")
                            note_str = note_raw.strip()
                        if j < n and s[j] == "{":
                            keys_str, j = read_balanced(s, j)
                            out.append(self._render_cite(keys_str, note_str))
                            i = j
                            continue
                    if cmd == "label" and j < n and s[j] == "{":
                        lbl, j = read_balanced(s, j)
                        out.append(f'<span id="{slugify_label(lbl.strip())}"></span>')
                        i = j
                        continue
                    out.append(mcmd.group(0))
                    i = j
                    continue

            if ch == "~":
                out.append(" ")
                i += 1
            elif ch == "{":
                inner, j = read_balanced(s, i)
                out.append(self.convert_inline(inner))
                i = j
            elif ch == "<":
                out.append("&lt;")
                i += 1
            elif ch == ">" and (i == 0 or s[i - 1] != "-"):
                out.append("&gt;")
                i += 1
            elif ch == "-" and s[i : i + 3] == "---":
                out.append("—")
                i += 3
            elif ch == "-" and s[i : i + 2] == "--":
                out.append("–")
                i += 2
            else:
                out.append(ch)
                i += 1

        res = "".join(out)
        res = res.replace("{{", "&#123;&#123;")
        res = self._normalize_box_refs(res, linkify=linkify_boxes)
        return res

    @staticmethod
    def _escape_html(s: str) -> str:
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

    @staticmethod
    def _strip_cmd_args(s: str, cmd: str, nargs: int) -> str:
        pat = re.compile(r"\\" + re.escape(cmd) + r"(?![a-zA-Z])")
        while True:
            m = pat.search(s)
            if not m:
                break
            j = m.end()
            for _ in range(nargs):
                while j < len(s) and s[j].isspace():
                    j += 1
                if j < len(s) and s[j] == "{":
                    _, j = read_balanced(s, j)
            s = s[: m.start()] + s[j:]
        return s

    def _render_ref(self, key: str, is_eq: bool) -> str:
        info = self.index.labels.get(key)
        if not info:
            return f"({key})" if is_eq else key
        text = f"({info.display})" if is_eq else info.display
        href = f"/{info.page}#{info.anchor}" if info.anchor else f"/{info.page}"
        return f"[{text}]({href})"

    def _render_cite(self, keys_str: str, note: str = "") -> str:
        nums: list[int] = []
        for raw_k in keys_str.split(","):
            k = raw_k.strip()
            if not k:
                continue
            entry = self.index.refs_by_key.get(k)
            if entry:
                nums.append(int(entry["num"]))
            else:
                m = re.match(r"ref(\d+)$", k)
                if m:
                    nums.append(int(m.group(1)))
        if not nums:
            return ""
        nums_json = ",".join(str(n) for n in nums)
        if note:
            esc_note = self._escape_html(note)
            return f'<CiteRef :ids="[{nums_json}]" note="{esc_note}" />'
        return f'<CiteRef :ids="[{nums_json}]" />'

    def convert_blocks(self, tex: str) -> str:
        """Recursively convert block-level LaTeX into VitePress Markdown + Vue components."""
        tex = tex.strip()
        # Strip leading \providecommand lines
        tex = re.sub(r"\\providecommand\{[^{}]*\}\{[^{}]*\}\s*", "", tex)

        block_re = re.compile(
            r"\\chapter(\*?)\{|"
            r"\\section(\*?)\{|"
            r"\\subsection(\*?)\{|"
            r"\\begin\{([a-zA-Z*]+)\}|"
            r"\\\["
        )

        out: list[str] = []
        pos = 0
        while pos < len(tex):
            m = block_re.search(tex, pos)
            if not m:
                tail = tex[pos:].strip()
                if tail:
                    out.append(self._convert_paragraphs(tail))
                break

            before = tex[pos : m.start()].strip()
            if before:
                out.append(self._convert_paragraphs(before))

            tok = m.group(0)
            if tok.startswith("\\chapter"):
                starred = m.group(1) == "*"
                title_raw, end_p = read_balanced(tex, m.end() - 1)
                ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                if ml:
                    end_p += ml.end()
                # Also strip optional \addcontentsline and \markboth right after \chapter*
                while True:
                    m2 = re.match(r"\s*\\(addcontentsline|markboth)", tex[end_p:])
                    if not m2:
                        break
                    cmd2 = m2.group(1)
                    j = end_p + m2.end()
                    for _ in range(3 if cmd2 == "addcontentsline" else 2):
                        while j < len(tex) and tex[j].isspace():
                            j += 1
                        _, j = read_balanced(tex, j)
                    end_p = j

                title_md = self.convert_inline(title_raw).strip()
                if not starred and self.chap_num:
                    prefix = f"附录 {self.chap_num}" if self.is_app else f"第 {self.chap_num} 章"
                    out.append(f"# {prefix}　{title_md}")
                else:
                    out.append(f"# {title_md}")
                pos = end_p

            elif tok.startswith("\\section"):
                starred = m.group(2) == "*"
                title_raw, end_p = read_balanced(tex, m.end() - 1)
                lbl = None
                ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                if ml:
                    lbl = ml.group(1).strip()
                    end_p += ml.end()
                title_md = self.convert_inline(title_raw).strip()
                anchor_suffix = f" {{#{slugify_label(lbl)}}}" if lbl else ""
                if not starred and self.chap_num:
                    self.sec_cnt += 1
                    self.subsec_cnt = 0
                    sec_num = f"{self.chap_num}.{self.sec_cnt}"
                    heading = f"## {sec_num}　{title_md}{anchor_suffix}"
                else:
                    heading = f"## {title_md}{anchor_suffix}"

                out.append(heading)
                pos = end_p

            elif tok.startswith("\\subsection"):
                starred = m.group(3) == "*"
                title_raw, end_p = read_balanced(tex, m.end() - 1)
                lbl = None
                ml = re.match(r"\s*\\label\{([^}]+)\}", tex[end_p:])
                if ml:
                    lbl = ml.group(1).strip()
                    end_p += ml.end()
                title_md = self.convert_inline(title_raw).strip()
                anchor_suffix = f" {{#{slugify_label(lbl)}}}" if lbl else ""
                if not starred and self.chap_num:
                    self.subsec_cnt += 1
                    sub_num = f"{self.chap_num}.{self.sec_cnt}.{self.subsec_cnt}"
                    out.append(f"### {sub_num}　{title_md}{anchor_suffix}")
                else:
                    out.append(f"### {title_md}{anchor_suffix}")
                pos = end_p

            elif tok == "\\[":
                end_idx = tex.find("\\]", m.end())
                if end_idx == -1:
                    raise ValueError("Unclosed \\[ display math")
                math_body = tex[m.end() : end_idx]
                out.append(self._render_display_math(math_body, env_name=None))
                pos = end_idx + 2

            else:
                env = m.group(4)
                body, end_p = find_env_end(tex, m.end(), env)
                if env in ("equation", "equation*", "align", "align*"):
                    out.append(self._render_display_math(body, env_name=env))
                elif env == "algobox":
                    out.append(self._render_algobox(body))
                elif env == "advbox":
                    out.append(self._render_advbox(body))
                elif env in THEOREM_LABELS:
                    out.append(self._render_theorem(env, body))
                elif env == "proof":
                    out.append(self._render_proof(body))
                elif env == "qa":
                    out.append(self._render_qa(body))
                elif env == "figure":
                    out.append(self._render_figure(body))
                elif env == "table":
                    out.append(self._render_table(body))
                elif env == "center":
                    out.append(self._render_center(body))
                elif env in ("itemize", "enumerate"):
                    out.append(self._render_list(env, body))
                elif env == "flushright":
                    inner = self.convert_inline(body.strip())
                    out.append(f'<div class="book-signature">{inner}</div>')
                else:
                    out.append(self.convert_blocks(body))
                pos = end_p

        return "\n\n".join(chunk for chunk in out if chunk.strip())

    def _convert_paragraphs(self, text: str) -> str:
        # Split paragraphs on blank lines
        raw_paras = re.split(r"\n\s*\n", text.strip())
        converted = []
        for p in raw_paras:
            p = p.strip()
            if not p:
                continue
            # Clean layout-only lines
            if re.fullmatch(r"(\\(clearpage|newpage|medskip|smallskip|bigskip|noindent|small|vspace\{[^}]*\}|setlength\{[^}]*\}\{[^}]*\}|renewcommand\{[^}]*\}\{[^}]*\}|providecommand\{[^}]*\}\{[^}]*\})\s*)+", p):
                continue
            p_inline = self.convert_inline(p)
            sub_paras = [re.sub(r"[ \t]*\n[ \t]*", "", sp).strip() for sp in re.split(r"\n\s*\n", p_inline)]
            for sp in sub_paras:
                if sp:
                    converted.append(sp)
        return "\n\n".join(converted)

    def _resolve_math_refs(self, tex: str) -> str:
        def repl_eq(m: re.Match[str]) -> str:
            info = self.index.labels.get(m.group(1).strip())
            return f"({info.display})" if info else f"({m.group(1)})"

        def repl_ref(m: re.Match[str]) -> str:
            info = self.index.labels.get(m.group(1).strip())
            return info.display if info else m.group(1)

        def repl_cite(m: re.Match[str]) -> str:
            nums = []
            for raw_k in m.group(1).split(","):
                k = raw_k.strip()
                entry = self.index.refs_by_key.get(k)
                if entry:
                    nums.append(str(entry["num"]))
            return "[" + ", ".join(nums) + "]" if nums else ""

        tex = re.sub(r"\\eqref\{([^}]+)\}", repl_eq, tex)
        tex = re.sub(r"\\ref\{([^}]+)\}", repl_ref, tex)
        tex = re.sub(r"\\cite\{([^}]+)\}", repl_cite, tex)
        return tex

    def _render_display_math(self, body: str, env_name: str | None) -> str:
        labels = [m.group(1).strip() for m in re.finditer(r"\\label\{([^}]+)\}", body)]
        clean = re.sub(r"\\label\{[^}]+\}", "", body).strip()
        clean = self._resolve_math_refs(expand_math_macros(clean))
        if env_name in ("align", "align*"):
            math_tex = f"\\begin{{{env_name}}}\n{clean}\n\\end{{{env_name}}}"
        else:
            math_tex = clean
        anchors = "".join(f'<span id="{slugify_label(l)}" class="eq-anchor"></span>' for l in labels)
        if anchors:
            return f'<div class="eq-block">{anchors}\n\n$$\n{math_tex}\n$$\n\n</div>'
        return f'<div class="eq-block">\n\n$$\n{math_tex}\n$$\n\n</div>'

    def _render_algobox(self, body: str) -> str:
        # First argument is {TITLE}
        s = body.lstrip()
        title_raw = ""
        if s.startswith("{"):
            title_raw, rest_idx = read_balanced(s, 0)
            s = s[rest_idx:].strip()
        title_md = self.convert_inline(title_raw).strip()
        m_num = re.search(r"算法\s*([0-9A-Z]+(?:\.[0-9]+)?)", title_raw)
        base_id = f"algo-{m_num.group(1).replace('.', '-')}" if m_num else f"algo-{self.slug}-{len(self.index.algos) + 1}"
        cnt = self.index.algo_id_counts.get(base_id, 0)
        self.index.algo_id_counts[base_id] = cnt + 1
        anchor_id = base_id if cnt == 0 else f"{base_id}-{cnt + 1}"
        self.index.algos.append({
            "id": anchor_id,
            "slug": self.slug,
            "chap_short": f"附录 {self.chap_num}" if self.is_app else f"第 {self.chap_num} 章",
            "chap_title": self.page_title,
            "title": title_md,
        })
        inner_md = self.convert_blocks(s)
        return f'<AlgoBox id="{anchor_id}">\n<template #title>\n\n{title_md}\n\n</template>\n\n{inner_md}\n\n</AlgoBox>'

    def _render_advbox(self, body: str) -> str:
        s = re.sub(r"^\s*\\small\b", "", body).strip()
        anchor_id = ""
        title_md = ""

        # Pattern 1: \textbf{框/方框/Box X.Y：...}
        m_tb = re.match(r"\\textbf\{", s)
        if m_tb:
            arg, after_tb = read_balanced(s, m_tb.end() - 1)
            m_bnum = re.match(r"(?:方?框|Box)\s*([0-9A-Z]+\.[0-9]+)(.*)", arg.strip(), re.S)
            if m_bnum:
                bnum = m_bnum.group(1)
                anchor_id = f"box-{bnum.replace('.', '-')}"
                title_md = self.convert_inline(f"Box {bnum}{m_bnum.group(2)}", linkify_boxes=False).strip()
                rest = s[after_tb:]
                rest = re.sub(r"^\s*(?:\\par|\\medskip|\\smallskip|\\bigskip)\s*", "", rest)
                rest = re.sub(r"^\s*(?:\\par|\\medskip|\\smallskip|\\bigskip)\s*", "", rest)
                s = rest.strip()

        # Pattern 2: wraps \begin{proof}[Box/框 X.Y：...]
        if not anchor_id:
            m_pb = re.match(r"\\begin\{proof\}\[(?:\\normalfont\\bfseries\s*)?(?:方?框|Box)\s*([0-9A-Z]+\.[0-9]+)", s)
            if m_pb:
                bnum = m_pb.group(1)
                anchor_id = f"box-{bnum.replace('.', '-')}"

        id_attr = f' id="{anchor_id}"' if anchor_id else ""
        inner_md = self.convert_blocks(s)
        if title_md:
            return f"<AdvBox{id_attr}>\n<template #title>\n\n{title_md}\n\n</template>\n\n{inner_md}\n\n</AdvBox>"
        return f"<AdvBox{id_attr}>\n\n{inner_md}\n\n</AdvBox>"

    def _render_theorem(self, env: str, body: str) -> str:
        self.thm_cnts[env] += 1
        num_str = f"{self.chap_num}.{self.thm_cnts[env]}" if self.chap_num else str(self.thm_cnts[env])
        kind_zh = THEOREM_LABELS[env]

        s = body.lstrip()
        opt_title = ""
        if s.startswith("["):
            opt_title, j = read_balanced(s, 0, "[", "]")
            s = s[j:].lstrip()
        lbl = ""
        ml = re.match(r"\\label\{([^}]+)\}\s*", s)
        if ml:
            lbl = ml.group(1).strip()
            s = s[ml.end() :]

        title_str = f"{kind_zh} {num_str}"
        if opt_title.strip():
            title_str += f"（{self.convert_inline(opt_title.strip())}）"
        anchor_id = slugify_label(lbl) if lbl else f"{env}-{num_str.replace('.', '-')}"
        if env in ("definition", "theorem", "lemma", "proposition", "corollary"):
            self.index.theorems.append({
                "id": anchor_id,
                "kind": env,
                "kind_zh": kind_zh,
                "num": num_str,
                "slug": self.slug,
                "chap_title": self.page_title,
                "title": title_str,
            })
        inner_md = self.convert_blocks(s)
        return f'<TheoremBox kind="{env}" id="{anchor_id}">\n<template #title>\n\n{title_str}\n\n</template>\n\n{inner_md}\n\n</TheoremBox>'

    def _render_proof(self, body: str) -> str:
        s = body.lstrip()
        opt_title = "证明"
        if s.startswith("["):
            raw_t, j = read_balanced(s, 0, "[", "]")
            opt_title = self.convert_inline(raw_t.strip(), linkify_boxes=False)
            s = s[j:].lstrip()
        s = re.sub(r"^\\mbox\{\}\s*\\par\s*", "", s)
        inner_md = self.convert_blocks(s)
        return f"<ProofBox>\n<template #title>\n\n{opt_title}\n\n</template>\n\n{inner_md}\n\n</ProofBox>"

    def _render_qa(self, body: str) -> str:
        items = self._split_list_items(body)
        cards = []
        for idx_i, item in enumerate(items, 1):
            # Split at \textbf{答：}
            m_ans = re.search(r"\\textbf\{答：\}\s*", item)
            if m_ans:
                q_part = item[: m_ans.start()].strip()
                a_part = item[m_ans.end() :].strip()
                q_part = re.sub(r"^\\textbf\{问：\}\s*", "", q_part)
                q_part = re.sub(r"\\par\s*$", "", q_part).strip()
                q_md = self.convert_inline(q_part)
                a_md = self.convert_blocks(a_part)
                cards.append(
                    f'<QaItem :index="{idx_i}">\n<template #question>\n\n{q_md}\n\n</template>\n\n{a_md}\n\n</QaItem>'
                )
            else:
                cards.append(
                    f'<QaItem :index="{idx_i}">\n\n{self.convert_blocks(item)}\n\n</QaItem>'
                )
        return '<div class="qa-list">\n\n' + "\n\n".join(cards) + "\n\n</div>"

    def _render_figure(self, body: str) -> str:
        # Extract caption (\caption or \caption*), label, and one or more \includegraphics + optional subcaptions
        lbl = ""
        ml = re.search(r"\\label\{([^}]+)\}", body)
        if ml:
            lbl = ml.group(1).strip()

        caption_md = ""
        fig_label_text = ""
        m_cap = re.search(r"\\caption(\*?)\{", body)
        if m_cap:
            starred = m_cap.group(1) == "*"
            cap_raw, _ = read_balanced(body, m_cap.end() - 1)
            caption_md = self.convert_inline(cap_raw.strip())
            if not starred:
                self.fig_cnt += 1
                num_str = f"{self.chap_num}.{self.fig_cnt}" if self.chap_num else str(self.fig_cnt)
                fig_label_text = f"图 {num_str}"

        # Extract images and optional sub-descriptions (e.g. fig_2_7a + subcaption + fig_2_7b + subcaption)
        img_matches = list(re.finditer(r"\\includegraphics(?:\[([^\]]*)\])?\{([^}]+)\}", body))
        items: list[dict[str, str]] = []
        for idx_img, im in enumerate(img_matches):
            opts = im.group(1) or ""
            src_path = im.group(2).strip()
            stem = pathlib.Path(src_path).stem
            web_src = f"/figs/{stem}.webp"
            # Width ratio hint
            mw = re.search(r"width\s*=\s*([0-9.]+)", opts)
            width_pct = int(round(float(mw.group(1)) * 100)) if mw else 80
            width_pct = max(35, min(100, width_pct))

            # Check for subcaption right after this image (before next image or \caption)
            sub_start = im.end()
            sub_end = img_matches[idx_img + 1].start() if idx_img + 1 < len(img_matches) else (m_cap.start() if m_cap else len(body))
            between = body[sub_start:sub_end].strip()
            between = re.sub(r"^\\\\(?:\[[^\]]*\])?\s*", "", between)
            between = re.sub(r"\\\\(?:\[[^\]]*\])?\s*$", "", between).strip()
            sub_md = self.convert_inline(between).strip() if between else ""
            items.append({"src": web_src, "width": f"{width_pct}%", "sub": sub_md})

        id_attr = f' id="{slugify_label(lbl)}"' if lbl else ""
        label_attr = f' label="{fig_label_text}"' if fig_label_text else ""
        if len(items) == 1 and not items[0]["sub"]:
            it = items[0]
            return (
                f'<BookFigure{id_attr}{label_attr} src="{it["src"]}" max-width="{it["width"]}">\n'
                f"<template #caption>\n\n{caption_md}\n\n</template>\n"
                f"</BookFigure>"
            )
        # Multi-image figure (like Fig 2.7 a/b)
        images_json = json.dumps(items, ensure_ascii=False).replace("'", "&#39;")
        return (
            f"<BookFigure{id_attr}{label_attr} :images='{images_json}'>\n"
            f"<template #caption>\n\n{caption_md}\n\n</template>\n"
            f"</BookFigure>"
        )

    def _render_table(self, body: str) -> str:
        lbl = ""
        ml = re.search(r"\\label\{([^}]+)\}", body)
        if ml:
            lbl = ml.group(1).strip()

        self.tab_cnt += 1
        num_str = f"{self.chap_num}.{self.tab_cnt}" if self.chap_num else str(self.tab_cnt)
        tab_label = f"表 {num_str}"

        caption_md = ""
        m_cap = re.search(r"\\caption\*?\{", body)
        if m_cap:
            cap_raw, _ = read_balanced(body, m_cap.end() - 1)
            cap_raw = re.sub(r"^[：:]\s*", "", cap_raw.strip())
            caption_md = self.convert_inline(cap_raw)

        m_tab = re.search(r"\\begin\{tabular\}", body)
        table_md = ""
        if m_tab:
            tab_body, _ = find_env_end(body, m_tab.end(), "tabular")
            table_md = self._tabular_to_markdown(tab_body)

        id_attr = f' id="{slugify_label(lbl)}"' if lbl else ""
        return (
            f'<AcademicTable{id_attr} label="{tab_label}">\n'
            f"<template #caption>\n\n{caption_md}\n\n</template>\n\n"
            f"{table_md}\n\n"
            f"</AcademicTable>"
        )

    def _render_center(self, body: str) -> str:
        if "\\captionof{figure}" in body or "\\includegraphics" in body:
            # Convert \captionof{figure}{...} to \caption{...} and reuse _render_figure
            norm = re.sub(r"\\captionof\{figure\}\{", r"\\caption{", body)
            return self._render_figure(norm)
        if "\\begin{tabular}" in body:
            m_tab = re.search(r"\\begin\{tabular\}", body)
            tab_body, _ = find_env_end(body, m_tab.end(), "tabular")
            table_md = self._tabular_to_markdown(tab_body)
            return f"<AcademicTable>\n\n{table_md}\n\n</AcademicTable>"
        return f'<div class="book-center">\n\n{self.convert_blocks(body)}\n\n</div>'

    def _tabular_to_markdown(self, tab_body: str) -> str:
        s = tab_body.lstrip()
        col_spec = ""
        if s.startswith("{"):
            col_spec, j = read_balanced(s, 0)
            s = s[j:].strip()

        # Parse column alignments from col_spec
        aligns: list[str] = []
        i = 0
        while i < len(col_spec):
            ch = col_spec[i]
            if ch in ("l", "c", "r"):
                aligns.append(ch)
                i += 1
            elif ch == "p" and i + 1 < len(col_spec) and col_spec[i + 1] == "{":
                aligns.append("l")
                _, i = read_balanced(col_spec, i + 1)
            elif ch == "@" and i + 1 < len(col_spec) and col_spec[i + 1] == "{":
                _, i = read_balanced(col_spec, i + 1)
            else:
                i += 1

        # Remove \toprule, \midrule, \bottomrule, \hline
        s = re.sub(r"\\(toprule|midrule|bottomrule|hline)\b", "", s).strip()

        # Split rows on \\ (outside math/braces)
        rows_raw = self._split_latex_rows(s)
        rows: list[list[str]] = []
        for r in rows_raw:
            r = r.strip()
            if not r:
                continue
            cells = self._split_latex_cells(r)
            conv_cells = []
            for c in cells:
                cc = self.convert_inline(c.strip())
                cc = re.sub(r"\s*\n\s*", " ", cc)
                # Escape pipe characters outside math for GFM table safety
                cc = self._escape_pipes_outside_math(cc)
                conv_cells.append(cc)
            if any(x for x in conv_cells):
                rows.append(conv_cells)

        if not rows:
            return ""
        ncols = max(len(r) for r in rows)
        for r in rows:
            while len(r) < ncols:
                r.append("")

        sep_cells = []
        for idx_c in range(ncols):
            al = aligns[idx_c] if idx_c < len(aligns) else "l"
            if al == "c":
                sep_cells.append(":---:")
            elif al == "r":
                sep_cells.append("---:")
            else:
                sep_cells.append(":---")

        lines = [
            "| " + " | ".join(rows[0]) + " |",
            "| " + " | ".join(sep_cells) + " |",
        ]
        for r in rows[1:]:
            lines.append("| " + " | ".join(r) + " |")
        return "\n".join(lines)

    @staticmethod
    def _escape_pipes_outside_math(s: str) -> str:
        out = []
        in_math = False
        i = 0
        while i < len(s):
            if s[i] == "\\" and i + 1 < len(s):
                out.append(s[i : i + 2])
                i += 2
                continue
            if s[i] == "$":
                in_math = not in_math
                out.append("$")
                i += 1
                continue
            if s[i] == "|":
                # Inside GFM tables, even pipes inside math like $p(a|s)$ can split table cells in markdown-it!
                # Replace | inside math with \mid or \vert, and outside math with \|!
                out.append(r"\vert " if in_math else r"\|")
                i += 1
                continue
            out.append(s[i])
            i += 1
        return "".join(out)

    @staticmethod
    def _split_latex_rows(s: str) -> list[str]:
        rows = []
        buf = []
        depth = 0
        i = 0
        while i < len(s):
            if s[i] == "{":
                depth += 1
                buf.append("{")
                i += 1
            elif s[i] == "}":
                depth = max(0, depth - 1)
                buf.append("}")
                i += 1
            elif depth == 0 and s[i : i + 2] == "\\\\":
                rows.append("".join(buf))
                buf = []
                i += 2
                mopt = re.match(r"\s*\[[^\]]*\]", s[i:])
                if mopt:
                    i += mopt.end()
            else:
                buf.append(s[i])
                i += 1
        if buf:
            rows.append("".join(buf))
        return rows

    @staticmethod
    def _split_latex_cells(row: str) -> list[str]:
        cells = []
        buf = []
        depth = 0
        i = 0
        while i < len(row):
            if row[i] == "\\" and i + 1 < len(row):
                buf.append(row[i : i + 2])
                i += 2
                continue
            if row[i] == "{":
                depth += 1
            elif row[i] == "}":
                depth = max(0, depth - 1)
            if depth == 0 and row[i] == "&":
                cells.append("".join(buf))
                buf = []
            else:
                buf.append(row[i])
            i += 1
        cells.append("".join(buf))
        return cells

    def _render_list(self, env: str, body: str) -> str:
        s = body.lstrip()
        opts = ""
        if s.startswith("["):
            opts, j = read_balanced(s, 0, "[", "]")
            s = s[j:].strip()

        cls_list = ["book-list"]
        if env == "enumerate":
            tag = "ol"
            if r"(\alph*)" in opts:
                cls_list.append("list-alpha")
            elif re.search(r"label\s*=\s*(?:,|$)", opts):
                cls_list.append("list-plain")
        else:
            tag = "ul"
            if "diamond" in opts:
                cls_list.append("list-diamond")
            elif "label=--" in opts or "label=$-$" in opts:
                cls_list.append("list-dash")

        items = self._split_list_items(s)
        rendered_items = []
        for it in items:
            inner = self.convert_blocks(it.strip())
            rendered_items.append(f"<li>\n\n{inner}\n\n</li>")
        cls_attr = " ".join(cls_list)
        return f'<{tag} class="{cls_attr}">\n' + "\n".join(rendered_items) + f"\n</{tag}>"

    @staticmethod
    def _split_list_items(s: str) -> list[str]:
        """Split \\item occurrences at depth 0 (ignoring \\item inside nested itemize/enumerate/qa)."""
        items: list[str] = []
        tok_re = re.compile(r"\\begin\{(itemize|enumerate|qa)\}|\\end\{(itemize|enumerate|qa)\}|\\item(?![a-zA-Z])")
        depth = 0
        starts: list[int] = []
        pos = 0
        while True:
            m = tok_re.search(s, pos)
            if not m:
                break
            if m.group(1):
                depth += 1
            elif m.group(2):
                depth = max(0, depth - 1)
            elif depth == 0:
                starts.append(m.start())
            pos = m.end()

        for k, st in enumerate(starts):
            end = starts[k + 1] if k + 1 < len(starts) else len(s)
            chunk = s[st + len("\\item") : end].lstrip()
            # Optional custom \item[label]
            if chunk.startswith("["):
                opt_lbl, j = read_balanced(chunk, 0, "[", "]")
                chunk = f"{opt_lbl} " + chunk[j:].lstrip()
            items.append(chunk.strip())
        return items


def generate_index_page() -> str:
    return """---
layout: doc
aside: false
prev: false
next:
  text: '前言'
  link: '/preface'
---

<div class="book-cover">
  <h1 class="cover-title">强化学习的数学原理</h1>
  <p class="cover-subtitle">Mathematical Foundations of Reinforcement Learning</p>
  <p class="cover-author">赵世钰　著</p>
  <p class="cover-note">根据作者开放获取的英文版翻译，仅供学习交流，非官方出版物。</p>
</div>

<BookFigure label="图 1" src="/figs/fig_1.webp" max-width="76%">
<template #caption>

本书的内容结构图。

</template>
</BookFigure>

## 目录

<div class="toc-grid">

### 前言与导读
- [前言](/preface)
- [本书概览](/overview)

### 第一部分：基础工具
- [第 1 章　基本概念](/ch01)
- [第 2 章　状态值与贝尔曼方程](/ch02)
- [第 3 章　最优状态值与贝尔曼最优方程](/ch03)

### 第二部分：算法与方法
- [第 4 章　值迭代与策略迭代](/ch04)
- [第 5 章　蒙特卡洛方法](/ch05)
- [第 6 章　随机近似](/ch06)
- [第 7 章　时序差分方法](/ch07)
- [第 8 章　值函数方法](/ch08)
- [第 9 章　策略梯度方法](/ch09)
- [第 10 章　演员-评论家方法](/ch10)

### 附录与参考
- [附录 A　概率论预备知识](/appA)
- [附录 B　测度论概率](/appB)
- [附录 C　序列的收敛性](/appC)
- [附录 D　梯度下降预备知识](/appD)
- [定义与算法索引](/glossary)
- [符号表](/symbols)
- [参考文献](/references)

</div>
"""


def generate_glossary_page(index: GlobalIndex) -> str:
    lines = [
        "---",
        'title: "定义与算法索引"',
        "---",
        "",
        "# 定义与算法索引",
        "",
        "## 算法索引",
        "",
        '<div class="index-list">',
        "",
    ]
    for a in index.algos:
        lines.extend([
            '<div class="index-row">',
            '<div class="index-link">',
            "",
            f'[{a["title"]}](/{a["slug"]}#{a["id"]})',
            "",
            "</div>",
            f'<div class="index-meta">{a["chap_short"]}</div>',
            "</div>",
            "",
        ])
    lines.extend(["</div>", "", "## 定义、定理与引理", ""])

    # Group formal results by chapter
    by_ch_thm: dict[str, list[dict[str, str]]] = {}
    for t in index.theorems:
        by_ch_thm.setdefault(t["chap_title"], []).append(t)
    for chap_title, items in by_ch_thm.items():
        lines.append(f"### {chap_title}")
        lines.append("")
        lines.append('<div class="index-list">')
        lines.append("")
        for t in items:
            lines.extend([
                '<div class="index-row">',
                f'<div class="index-kind kind-{t["kind"]}">{t["kind_zh"]}</div>',
                '<div class="index-link">',
                "",
                f'[{t["title"]}](/{t["slug"]}#{t["id"]})',
                "",
                "</div>",
                "</div>",
                "",
            ])
        lines.extend(["</div>", ""])

    lines.extend(["## 核心概念索引", ""])
    by_ch_con: dict[str, list[dict[str, str]]] = {}
    for c in index.concepts:
        by_ch_con.setdefault(c["chap_title"], []).append(c)
    for chap_title, items in by_ch_con.items():
        lines.append(f"### {chap_title}")
        lines.append("")
        lines.append('<div class="concept-grid">')
        lines.append("")
        for c in items:
            lines.extend([
                '<div class="concept-chip">',
                "",
                f'[{c["label"]}](/{c["slug"]}#{c["id"]})',
                "",
                "</div>",
                "",
            ])
        lines.extend(["</div>", ""])

    return "\n".join(lines)


def generate_references_page(bib_entries: list[dict[str, str | int]]) -> str:
    lines = [
        "---",
        'title: "参考文献"',
        "---",
        "",
        "# 参考文献",
        "",
        '<div class="bib-list">',
        "",
    ]
    for e in bib_entries:
        num = e["num"]
        formatted = format_bib_entry(e)
        lines.append(f'<div class="bib-item" id="ref-{num}"><span class="bib-num">[{num}]</span><div class="bib-text">\n\n{formatted}\n\n</div></div>')
    lines.append("\n</div>\n")
    return "\n".join(lines)


def main() -> None:
    WEB_SRC.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    bib_entries = parse_bibtex(ROOT / "refs.bib")
    print(f"Parsed {len(bib_entries)} bibliography entries from refs.bib")

    # Save refs.json for Vue CiteRef hover/click popups
    refs_json = {
        str(e["num"]): {
            "num": e["num"],
            "key": e["key"],
            "author": format_authors(str(e.get("author", ""))),
            "title": str(e.get("title", "")),
            "year": str(e.get("year", "")),
            "venue": str(
                e.get("journal")
                or e.get("booktitle")
                or e.get("publisher")
                or e.get("school")
                or e.get("note")
                or ""
            ),
            "formatted": format_bib_entry(e).replace("*", ""),
        }
        for e in bib_entries
    }
    (DATA_DIR / "refs.json").write_text(
        json.dumps(refs_json, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Pass 1: build global label index
    index = build_label_index(bib_entries)
    print(f"Indexed {len(index.labels)} labels across {len(BOOK_PAGES)} pages")

    # Pass 2: convert each TeX file to VitePress Markdown
    for slug, path, title, chap_num, is_app in BOOK_PAGES:
        tex = strip_comments(path.read_text(encoding="utf-8"))
        conv = PageConverter(slug, title, chap_num, is_app, index)
        md_body = conv.convert_blocks(tex)
        frontmatter = f'---\ntitle: "{title}"\n---\n\n'
        (WEB_SRC / f"{slug}.md").write_text(frontmatter + md_body + "\n", encoding="utf-8")
        print(f"  Generated {slug}.md ({len(md_body):,} chars)")

    # Index, Glossary & References pages
    (WEB_SRC / "index.md").write_text(generate_index_page(), encoding="utf-8")
    (WEB_SRC / "glossary.md").write_text(generate_glossary_page(index), encoding="utf-8")
    (WEB_SRC / "references.md").write_text(generate_references_page(bib_entries), encoding="utf-8")
    print(
        f"Generated index.md, glossary.md ({len(index.algos)} algos, "
        f"{len(index.theorems)} theorems/defs, {len(index.concepts)} concepts), and references.md"
    )


if __name__ == "__main__":
    main()
