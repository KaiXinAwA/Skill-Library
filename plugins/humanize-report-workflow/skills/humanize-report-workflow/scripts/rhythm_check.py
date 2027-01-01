#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""句法节律与表层特征计数器。

用途：humanize 出稿后，按段看句长分布有没有跨三档，有没有连续近似句，
有没有 not X but Y、序数骨架、em dash、分号连独立句、句中冒号、AI 高频词、
重复的过渡词、反射性模糊语。

用法：
    python rhythm_check.py <文件> [<文件> ...]
    python rhythm_check.py --json <文件>

纯标准库。读 UTF-8，写 UTF-8。数字是形态参考，不是检测器分数线，
也不预测任何检测器的结果。
"""

import json
import re
import statistics
import sys
from pathlib import Path

ABBREV = (
    "e.g.", "i.e.", "et al.", "etc.", "Fig.", "Figs.", "Table.", "Tables.",
    "No.", "vs.", "cf.", "Sec.", "Ch.", "App.", "Eq.", "Dr.", "Mr.", "Ms.",
    "Prof.", "St.", "Inc.", "Ltd.", "U.S.", "U.K.", "p.", "pp.", "vol.",
)

ORDINAL = re.compile(r"\b(First|Second|Third|Firstly|Secondly|Thirdly|firstly|secondly|thirdly)\b")
NUM_ORDINAL = re.compile(r"is the (first|second|third|1st|2nd|3rd)\b", re.IGNORECASE)
NOT_BUT = re.compile(r"\bnot\b[^.;]{0,90}?\bbut\b", re.IGNORECASE)
NOT_Y_BUT = re.compile(r"\b(is|are|was|were)\s+not\b[^.;]{0,90}?\b(it|they|this|that|these|those)\s+(is|are|was|were)\b", re.IGNORECASE)
EM_DASH = re.compile(r"\u2014|--")
NOMINAL = re.compile(r"\b\w+(?:tion|sion|ment|ance|ence|ency|ity|ness)s?\b", re.IGNORECASE)
WEAK_VERB = re.compile(
    r"\b(serves? as|played? a (?:key |vital |important )?role|is able to|are able to|"
    r"makes? use of|in order to|with regard to|in terms of|facilitates?|ensures?)\b",
    re.IGNORECASE,
)
ING_TAIL = re.compile(
    r",\s+(highlighting|underscoring|reflecting|showcasing|emphasizing|illustrating|"
    r"demonstrating|reinforcing|signaling)\b",
    re.IGNORECASE,
)
EXTREME = re.compile(r"\b(every|everyone|everything|always|never|nobody)\b", re.IGNORECASE)

# 2026-12-28 第四轮新增。词表取自公开的 AI 高频词清单，只作提示，不计分。
AI_WORDS = re.compile(
    r"\b(delve|delves|delving|leverage|leverages|leveraged|leveraging|utilize|utilizes|utilized|"
    r"utilizing|streamline|streamlines|streamlined|streamlining|foster|fosters|fostered|fostering|"
    r"facilitate|facilitates|facilitated|facilitating|pivotal|multifaceted|myriad|plethora|"
    r"realm of|landscape of|nuanced|underscore|underscores|underscoring)\b",
    re.IGNORECASE,
)
# 这两条是整句模板，单独按短语数。
AI_PHRASE = re.compile(r"\b(it is worth noting|it is important to note|it is worth mentioning)\b", re.IGNORECASE)
TRANSITIONS = re.compile(
    r"\b(Furthermore|Moreover|Additionally|In conclusion|In summary|To summarise|To summarize)\b"
    r"|\bThis (highlights|underscores|demonstrates the importance)\b",
    re.IGNORECASE,
)
HEDGE = re.compile(
    r"\b(generally speaking|in many cases|it can be argued|tends? to|can often|may often)\b",
    re.IGNORECASE,
)


def split_sentences(paragraph):
    text = paragraph
    for token in ABBREV:
        text = text.replace(token, token.replace(".", "\u2024"))
    # 人名缩写里的单字母加点不是句末，A. C. M. Yang 与 Guo, P. J. 这类不要切开。
    # 只在点后紧跟逗号、右括号或另一个单字母加点时才保护，Test C. If 这种仍按句末处理。
    text = re.sub(r"\b([A-Z])\.(?=\s*(?:[,)]|[A-Z]\.))", lambda m: m.group(1) + "\u2024", text)
    parts = re.split(r"(?<=[.!?])\s+", text)
    out = []
    for part in parts:
        part = part.replace("\u2024", ".").strip()
        if re.search(r"[A-Za-z]", part):
            out.append(part)
    return out


def word_count(sentence):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", sentence))


def looks_like_reference(block):
    lines = [line.strip() for line in block.splitlines() if line.strip()]
    if not lines:
        return False
    hits = sum(1 for line in lines if re.match(r"^(\[\d+\]|\d+[.)]\s|https?://)", line))
    if hits / len(lines) >= 0.6:
        return True
    # markdown 列表形式挂的参考文献：每条以 - 或 * 开头，且带 (20xx) 或 (19xx) 年份
    cited = sum(1 for line in lines if re.match(r"^[-*]\s", line) and re.search(r"\((19|20)\d\d[a-z]?\)", line))
    return cited / len(lines) >= 0.5


def count_mid_sentence_colons(sentences):
    """冒号前面不是一个完整句，就记一次。

    粗筛口径：冒号前那一段（上一个句读到冒号）不足 6 个词，基本就是
    The problem: nobody tests this 这类宣布式注入。完整句引导的冒号通常更长。
    """
    hits = 0
    for sentence in sentences:
        for match in re.finditer(r":", sentence):
            head = sentence[: match.start()]
            if word_count(head) <= 5:
                hits += 1
    return hits


def analyse(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]

    rows = []
    body = []
    all_lengths = []
    semicolons = 0
    mid_colons = 0
    for index, block in enumerate(blocks, 1):
        kept = []
        for line in block.splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            # 行首编号（1. 2. 3.）不是句末，先占位，避免把列表拆成一堆一两个词的句子
            stripped = re.sub(r"^(\d{1,2})\.(?=\s)", lambda m: m.group(1) + "\u2024", stripped)
            kept.append(stripped)
        flat = " ".join(kept)
        if flat.startswith(("#", "|", "```", ">")) or looks_like_reference(block):
            continue
        sentences = split_sentences(flat)
        if not sentences:
            continue
        lengths = [word_count(s) for s in sentences]
        all_lengths.extend(lengths)
        body.append(flat)
        semicolons += flat.count(";")
        mid_colons += count_mid_sentence_colons(sentences)
        rows.append({"para": index, "sentences": lengths})

    triples = 0
    for row in rows:
        run = 1
        for prev, cur in zip(row["sentences"], row["sentences"][1:]):
            run = run + 1 if abs(cur - prev) <= 3 else 1
            if run >= 3:
                triples += 1
                run = 1

    # 只统计参与计数的正文段，表格分隔线与参考文献段不进正文语料，
    # 否则 markdown 表格的 |---| 会被当成 em dash 计进去。
    whole = "\n".join(body)
    content_words = re.findall(r"[A-Za-z][A-Za-z'\-]*", whole)
    nominal = NOMINAL.findall(whole)
    ai_hits = [m.group(0).lower() for m in AI_WORDS.finditer(whole)]
    ai_hits += [m.group(0).lower() for m in AI_PHRASE.finditer(whole)]
    return {
        "file": str(path),
        "paragraphs": len(rows),
        "sentences": len(all_lengths),
        "avg": round(statistics.mean(all_lengths), 1) if all_lengths else 0,
        "std": round(statistics.pstdev(all_lengths), 1) if len(all_lengths) > 1 else 0,
        "min": min(all_lengths) if all_lengths else 0,
        "max": max(all_lengths) if all_lengths else 0,
        "short_le10": sum(1 for n in all_lengths if n <= 10),
        "long_ge25": sum(1 for n in all_lengths if n >= 25),
        "close_triples": triples,
        "not_but": len(NOT_BUT.findall(whole)),
        "not_y_but": len(NOT_Y_BUT.findall(whole)),
        "ordinals": len(ORDINAL.findall(whole)) + len(NUM_ORDINAL.findall(whole)),
        "em_dash": len(EM_DASH.findall(whole)),
        "nominal_ratio": round(len(nominal) / len(content_words), 3) if content_words else 0,
        "weak_verbs": len(WEAK_VERB.findall(whole)),
        "ing_tails": len(ING_TAIL.findall(whole)),
        "extremes": len(EXTREME.findall(whole)),
        "semicolons": semicolons,
        "mid_colons": mid_colons,
        "ai_words": len(ai_hits),
        "ai_word_list": sorted(set(ai_hits))[:8],
        "transitions": len(TRANSITIONS.findall(whole)),
        "hedges": len(HEDGE.findall(whole)),
        "per_paragraph": rows,
    }


def print_report(result):
    total = result["sentences"] or 1
    print(f"\n== {result['file']}")
    print(f"paragraphs {result['paragraphs']}   sentences {total}")
    print(f"avg {result['avg']}   std {result['std']}   min {result['min']}   max {result['max']}")
    print(
        "short(<=10) {0} ({1:.0%})   long(>=25) {2} ({3:.0%})".format(
            result["short_le10"], result["short_le10"] / total,
            result["long_ge25"], result["long_ge25"] / total,
        )
    )
    print(f"close triples {result['close_triples']}   not-but {result['not_but']}   "
          f"not-it-but {result['not_y_but']}   ordinals {result['ordinals']}   em-dash {result['em_dash']}")
    print(f"nominal ratio {result['nominal_ratio']:.0%}   weak verbs {result['weak_verbs']}   "
          f"ing tails {result['ing_tails']}   extremes {result['extremes']}")
    print(f"semicolons {result['semicolons']}   mid colons {result['mid_colons']}   "
          f"ai words {result['ai_words']}   transitions {result['transitions']}   hedges {result['hedges']}")
    print("per paragraph: " + " | ".join(
        "p{0}:{1}".format(r["para"], ",".join(str(n) for n in r["sentences"])) for r in result["per_paragraph"]
    ))
    flags = []
    if result["std"] and result["std"] < 7:
        flags.append("std below 7: whole section reads flat")
    if result["paragraphs"] and result["long_ge25"] == 0:
        flags.append("no sentence of 25+ words: over-split")
    if result["close_triples"]:
        flags.append("three near-equal sentences in a row")
    if result["not_but"] or result["not_y_but"]:
        flags.append("not-X-but-Y construction")
    if result["ordinals"] >= 3:
        flags.append("ordinal scaffolding")
    if result["em_dash"]:
        flags.append("em dash present")
    if result["nominal_ratio"] and result["nominal_ratio"] > 0.18:
        flags.append("high nominal ratio: concept-heavy, few actors")
    if result["weak_verbs"]:
        flags.append("weak verb phrase instead of a plain verb")
    if result["ing_tails"]:
        flags.append("trailing -ing evaluation")
    if result["extremes"] >= 5 and result["extremes"] / total >= 0.06:
        flags.append("sweeping words (every, always, never)")
    if result["semicolons"]:
        flags.append("semicolon joining independent clauses: use a period")
    if result["mid_colons"]:
        flags.append("mid-sentence colon: announcement pattern")
    if result["ai_words"]:
        flags.append("AI-leaning vocabulary: " + ", ".join(result["ai_word_list"]))
    if result["transitions"] >= 2:
        flags.append("repeated stock transitions (furthermore, moreover, additionally)")
    if result["hedges"] >= 3:
        flags.append("reflexive hedging (tends to, in many cases, generally speaking)")
    if flags:
        print("flags: " + "; ".join(flags))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    as_json = argv[1] == "--json"
    targets = argv[2:] if as_json else argv[1:]
    results = []
    for item in targets:
        path = Path(item)
        if not path.exists():
            print("missing: " + item)
            continue
        results.append(analyse(path))
    if as_json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for result in results:
            print_report(result)
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main(sys.argv))
