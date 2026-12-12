#!/usr/bin/env python3
"""文案 → 字级 span：每字一个 <span class="ch">，关键词再叠 kw。

用法：
    python3 split_text.py "我说过 GPT 的坏话。" --kw "GPT,坏话"
    python3 split_text.py "恭迎\nAstra 6.3。" --kw "Astra 6.3" --tag span

规则：
- 换行 → <br>
- 关键词整体包一层，但内部仍然逐字拆开（kw 是叠加类，不是替换结构）
- HTML 特殊字符转义，标点不拆出独立 span 会导致行尾断字，这里统一跟在前一个字后面
"""
import argparse
import html

NO_LINE_START = set("，。、；：？！）」』%,.!?;:)]}·—…")


def split(text: str, keywords: list[str]) -> str:
    keywords = sorted([k for k in keywords if k], key=len, reverse=True)
    out = []
    i = 0
    while i < len(text):
        ch = text[i]
        if ch == "\n":
            out.append("<br>")
            i += 1
            continue
        hit = next((k for k in keywords if text.startswith(k, i)), None)
        if hit:
            out.append('<span class="kw-group">')
            out.extend(f'<span class="ch kw">{html.escape(c)}</span>' for c in hit)
            out.append("</span>")
            i += len(hit)
            continue
        # 行尾标点粘到前一个字，避免单独成行
        if ch in NO_LINE_START and out and not out[-1].startswith("<"):
            out[-1] = out[-1][:-7] + html.escape(ch) + "</span>"
        else:
            out.append(f'<span class="ch">{html.escape(ch)}</span>')
        i += 1
    return "".join(out)


def fit(line_list: list[str], base: int = 118, max_chars: int = 9, min_fs: int = 64):
    """按最长行自动收缩字号，返回 (字号, 行距)。"""
    longest = max((len(l) for l in line_list), default=0)
    fs = base if longest <= max_chars else max(min_fs, int(base * max_chars / longest))
    return fs, round(fs * 1.26)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("text")
    ap.add_argument("--kw", default="", help="逗号分隔的关键词")
    ap.add_argument("--fit", action="store_true", help="同时打印建议字号")
    a = ap.parse_args()
    print(split(a.text, [k.strip() for k in a.kw.split(",")]))
    if a.fit:
        fs, lh = fit(a.text.split("\n"))
        print(f"font-size:{fs}px; line-height:{lh}px", flush=True)


if __name__ == "__main__":
    main()
