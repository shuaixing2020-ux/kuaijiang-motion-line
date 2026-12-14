#!/usr/bin/env python3
"""爆炸预算 Guard：把「突发 / 爆炸」从审美变成可执行的硬约束。

用法：
    python3 check_fx_budget.py cues.json

检查项（FAIL 会让脚本以 1 退出）：
  - explosions ≤5 次，单次 dur ≤0.6s，fx 全部在 EX01–EX08 白名单，info 非空
  - flashes ≤5 次，单次 ≤0.12s，相邻起点间隔 ≥0.5s
  - breaking ≤1 次，且只在开场前 3 秒
  - screens 从 0 开始连续无重叠；给了 lock_to_beat 时，屏起点 / 爆炸点 / 白闪落在拍点
  - screen 字段指向的屏必须存在，爆炸必须在对应屏内

cues.json 最小结构见 references/explosion-fx.md。
"""
import argparse
import json
import sys


FX_WHITELIST = {
    "EX01": "突发条拍入",
    "EX02": "全屏白闪",
    "EX03": "冲击波",
    "EX04": "碎片爆散",
    "EX05": "爆炸星芒",
    "EX06": "屏幕震击",
    "EX07": "数字砸落",
    "EX08": "放射速度线",
}

MAX_EXPLOSIONS = 5
MAX_EXPLOSION_DUR = 0.6
MAX_FLASHES = 5
MAX_FLASH_DUR = 0.12
MIN_FLASH_GAP = 0.5
MAX_BREAKING = 1
BREAKING_WINDOW = 3.0
EPS = 0.011


class Guard:
    def __init__(self):
        self.fails = []
        self.warns = []

    def fail(self, msg):
        self.fails.append(msg)

    def warn(self, msg):
        self.warns.append(msg)


def to_float(value, default=None):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def on_beat(t, beat, tol=EPS):
    if not beat or beat <= 0:
        return True
    nearest = round(t / beat) * beat
    return abs(t - nearest) <= tol


def validate(data, g):
    beat = to_float(data.get("beat_sec"), 0)
    lock = bool(data.get("lock_to_beat"))

    # ---- 屏时间轴 ----
    screens = data.get("screens", [])
    screen_by_id = {}
    total = None
    if screens:
        seen = set()
        prev_end = 0.0
        for i, s in enumerate(screens):
            sid = str(s.get("id", f"screen-{i}"))
            if sid in seen:
                g.fail(f"屏 id 重复: {sid}")
            seen.add(sid)
            t = to_float(s.get("t"))
            dur = to_float(s.get("dur"))
            if t is None or dur is None:
                g.fail(f"{sid}: t / dur 必须是数字")
                continue
            if t < -EPS:
                g.fail(f"{sid}: 起点不能为负 ({t})")
            if i == 0 and abs(t) > EPS:
                g.fail(f"首屏必须从 0 开始，当前 {t}")
            if i > 0:
                gap = t - prev_end
                if gap < -EPS:
                    g.fail(f"{sid}: 与上一屏重叠 {gap:.3f}s")
                elif gap > 0.05:
                    g.fail(f"{sid}: 与上一屏留了 {gap:.3f}s 空档")
            if dur <= 0:
                g.fail(f"{sid}: dur 必须 > 0")
            if lock and not on_beat(t, beat):
                g.fail(f"{sid}: 起点 {t}s 不在拍点（beat={beat}s）")
            screen_by_id[sid] = (t, t + dur)
            prev_end = t + dur
        total = prev_end
        # 原文件顺序也必须是时间顺序，防止 cues 与画面错位
        starts = [to_float(s.get("t"), 0) for s in screens]
        if starts != sorted(starts):
            g.fail("screens 未按时间升序排列")

    # ---- 爆炸 ----
    explosions = data.get("explosions", [])
    if len(explosions) > MAX_EXPLOSIONS:
        g.fail(f"爆炸次数 {len(explosions)} > {MAX_EXPLOSIONS}")
    for i, e in enumerate(explosions):
        label = str(e.get("screen", f"#{i+1}"))
        t = to_float(e.get("t"))
        dur = to_float(e.get("dur"))
        if t is None or dur is None:
            g.fail(f"爆炸 {label}: t / dur 必须是数字")
            continue
        if dur <= 0 or dur > MAX_EXPLOSION_DUR:
            g.fail(f"爆炸 {label}: dur={dur}s 超出 (0, {MAX_EXPLOSION_DUR}]")
        if not str(e.get("info", "")).strip():
            g.fail(f"爆炸 {label}: 缺 info（没有信息落点的爆炸就是空炸）")
        fx = e.get("fx", [])
        if not fx:
            g.fail(f"爆炸 {label}: fx 不能为空")
        for name in fx:
            if name not in FX_WHITELIST:
                g.fail(f"爆炸 {label}: fx「{name}」不在 EX01–EX08 白名单")
        if total is not None and (t < -EPS or t + dur > total + EPS):
            g.fail(f"爆炸 {label}: 超出全片时长 {total:.2f}s")
        if lock and not on_beat(t, beat):
            g.fail(f"爆炸 {label}: 起点 {t}s 不在拍点（beat={beat}s）")
        sid = e.get("screen")
        if sid is not None:
            if sid not in screen_by_id:
                g.fail(f"爆炸 {label}: screen「{sid}」不存在")
            else:
                st, et = screen_by_id[sid]
                if t < st - EPS or t > et + EPS:
                    g.fail(f"爆炸 {label}: t={t}s 不在屏 {sid} 的 [{st}, {et}] 内")
        elif screens:
            g.warn(f"爆炸 {label}: 没写 screen，无法核对落在哪一屏")

    # ---- 白闪 ----
    flashes = data.get("flashes", [])
    if len(flashes) > MAX_FLASHES:
        g.fail(f"白闪次数 {len(flashes)} > {MAX_FLASHES}")
    prev_flash = None
    for i, f in enumerate(flashes):
        t = to_float(f.get("t"))
        dur = to_float(f.get("dur"))
        if t is None or dur is None:
            g.fail(f"白闪 #{i+1}: t / dur 必须是数字")
            continue
        if dur <= 0 or dur > MAX_FLASH_DUR:
            g.fail(f"白闪 #{i+1}: dur={dur}s 超出 (0, {MAX_FLASH_DUR}]")
        if prev_flash is not None and t - prev_flash < MIN_FLASH_GAP - 1e-9:
            g.fail(f"白闪 #{i+1}: 距上一次仅 {t - prev_flash:.3f}s（需 ≥{MIN_FLASH_GAP}s）")
        if total is not None and (t < -EPS or t + dur > total + EPS):
            g.fail(f"白闪 #{i+1}: 超出全片时长")
        if lock and not on_beat(t, beat):
            g.fail(f"白闪 #{i+1}: 起点 {t}s 不在拍点（beat={beat}s）")
        prev_flash = t
    if [to_float(f.get("t"), 0) for f in flashes] != sorted(
        to_float(f.get("t"), 0) for f in flashes
    ):
        g.fail("flashes 未按时间升序排列")

    # ---- 突发条 ----
    breaking = data.get("breaking", [])
    if len(breaking) > MAX_BREAKING:
        g.fail(f"突发条 {len(breaking)} 次 > {MAX_BREAKING}")
    for i, b in enumerate(breaking):
        t = to_float(b.get("t"))
        if t is None:
            g.fail(f"突发条 #{i+1}: t 必须是数字")
            continue
        if t < -EPS or t >= BREAKING_WINDOW:
            g.fail(f"突发条 #{i+1}: 必须在开场前 {BREAKING_WINDOW}s（当前 {t}s）")
        if not str(b.get("label", "")).strip():
            g.fail(f"突发条 #{i+1}: label 不能为空")

    return total


def main():
    ap = argparse.ArgumentParser(description="校验突发/爆炸动效预算 cues.json")
    ap.add_argument("path", help="cues.json 路径")
    args = ap.parse_args()

    try:
        with open(args.path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"读取失败: {exc}")
        return 2

    g = Guard()
    total = validate(data, g)

    explosions = data.get("explosions", [])
    flashes = data.get("flashes", [])
    breaking = data.get("breaking", [])
    print(f"cues: {args.path}")
    print(
        f"屏 {len(data.get('screens', []))} 个 · 爆炸 {len(explosions)}/"
        f"{MAX_EXPLOSIONS} · 白闪 {len(flashes)}/{MAX_FLASHES} · "
        f"突发条 {len(breaking)}/{MAX_BREAKING}"
    )
    if total is not None:
        print(f"时长 {total:.2f}s")
    for w in g.warns:
        print("  WARN", w)
    for fail in g.fails:
        print("  FAIL", fail)
    if g.fails:
        print(f"\n不通过：{len(g.fails)} 项")
        return 1
    print("PASS 爆炸次数 / 时长 / 白闪间隔 / 突发位次全部在预算内")
    return 0


if __name__ == "__main__":
    sys.exit(main())
