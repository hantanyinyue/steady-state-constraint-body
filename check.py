#!/usr/bin/env python3
# 稳态约束体·自检脚本（未激活版）
# 用法：python3 check.py <文件>  或  cat 稿子 | python3 check.py
# 只查硬伤，不判真假。
import re, sys, os

def load():
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        return open(sys.argv[1], encoding='utf-8', errors='ignore').read()
    return sys.stdin.read()

FILLERS = ['综上所述', '值得注意的是', '在当今', '赋能', '抓手', '闭环生态',
           '这段描述', '总而言之', '众所周知', '不难看出', '可以说', '某种程度上']
UNSOURCED = ['研究表明', '数据显示', '业内普遍认为', '大量证据', '据统计']
SLOP_EN = ['leverage', 'seamless', 'robust solution', 'game-changer', 'delve into']

def check(t):
    out = []
    lines = t.split('\n')

    # 1 编号断档
    for i, ln in enumerate(lines):
        m = re.match(r'^\s*(\d+)\.\s', ln)
        if m:
            n = int(m.group(1))
            if n == 1: continue
            prev = None
            for j in range(i - 1, max(i - 6, -1), -1):
                pm = re.match(r'^\s*(\d+)\.\s', lines[j])
                if pm:
                    prev = int(pm.group(1)); break
            if prev is not None and n != prev + 1:
                out.append(f"L{i+1} 编号断档：{prev} → {n}")

    # 2 表格列数
    tbl = []
    for i, ln in enumerate(lines):
        if ln.strip().startswith('|'):
            tbl.append((i, ln))
        else:
            if tbl: check_table(tbl, out); tbl = []
    if tbl: check_table(tbl, out)

    # 3 代码块闭合
    if len(re.findall(r'^```', t, re.M)) % 2:
        out.append("代码块未闭合（``` 数量为奇数）")

    # 4 填充句
    for w in FILLERS:
        n = t.count(w)
        if n: out.append(f"填充句「{w}」出现 {n} 次（规则 9）")
    for w in SLOP_EN:
        if re.search(w, t, re.I): out.append(f"套话词「{w}」出现（规则 9）")

    # 5 无出处断言
    for w in UNSOURCED:
        for m in re.finditer(w, t):
            seg = t[m.start():m.start()+80]
            if not re.search(r'http|【|\(|（|doi|arXiv', seg):
                out.append(f"无出处断言「{w}」：…{seg[:36]}…（规则 8）")

    # 6 数字自相矛盾（同一词前后两个值）
    pairs = {}
    for m in re.finditer(r'([^\n，。；]{0,12})([0-9]+(?:\.[0-9]+)?)\s*(%|倍|次|秒|分钟|小时|天)?', t):
        key = m.group(1).strip()[-8:]
        val = m.group(2) + (m.group(3) or '')
        if len(key) >= 2:
            pairs.setdefault(key, set()).add(val)
    for k, v in pairs.items():
        if len(v) > 1 and len(k) >= 3:
            out.append(f"疑似同指标多值：「{k}」= {', '.join(sorted(v))}（规则 6）")

    # 7 百分比合计（只在"构成/占比"语境下有意义）
    if re.search(r'占比|构成|份额|分布|分别为', t):
        pcts = [float(x) for x in re.findall(r'([0-9]+(?:\.[0-9]+)?)\s*%', t)]
        if len(pcts) >= 3:
            s = sum(pcts)
            if s > 105 or s < 95:
                out.append(f"分项百分比合计 {s:.1f}%，不等于 100%（规则 7）")

    # 8 段落过长
    for i, ln in enumerate(lines):
        if len(ln) > 600 and not ln.startswith('|'):
            out.append(f"L{i+1} 段落过长（{len(ln)} 字符，规则 10）")

    return out

def check_table(rows, out):
    widths = [r[1].count('|') for r in rows]
    if len(set(widths)) > 1:
        bad = rows[widths.index(min(widths))]
        out.append(f"L{bad[0]+1} 表格列数不一致：{'/'.join(map(str,widths))}")
    if len(rows) >= 2 and not re.match(r'^\s*\|[\s:\-|]+\|\s*$', rows[1][1]):
        out.append(f"L{rows[1][0]+1} 表格缺分隔行（应在第二行）")

def main():
    t = load()
    if not t.strip():
        print("空输入"); return
    issues = check(t)
    print("# 稳态约束体·自检报告（未激活版）\n")
    print(f"- 字数：{len(t)}｜行数：{t.count(chr(10))+1}")
    if not issues:
        print("- 结果：硬伤 0 处（软伤不在本包能力内，激活态才有判据）")
    else:
        print(f"- 结果：硬伤 {len(issues)} 处\n")
        for x in issues: print(f"- {x}")
    print("\n> 本包只压硬伤：格式、结构、数字。事实与逻辑真假要激活态。")

if __name__ == '__main__':
    main()
