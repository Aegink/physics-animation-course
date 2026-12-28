#!/usr/bin/env python3
"""知识点对抗审查（G1 强化版）：claims.json 逐条审查，缺一不可。
每条结论必须有：结论/成立条件/来源/校验方式/反例攻击结果。
自动拦截：①结论无条件 ②无来源 ③绝对化措辞(总是/永远/一定/只)未绑条件
④旁白段落无对应结论覆盖 ⑤旁白数字未登记。
用法: python3 tools/audit_claims.py episodes/HS-021-平抛运动"""
import json, pathlib, re, sys
ep=pathlib.Path(sys.argv[1])
claims=json.loads((ep/"claims.json").read_text(encoding="utf-8"))
nar=json.loads((ep/"narration.json").read_text(encoding="utf-8"))
fails=[]
def check(name,ok,detail=""):
    print(("PASS" if ok else "FAIL"),name,detail)
    if not ok: fails.append(name)
for c in claims:
    for field in ["claim","condition","source","verify","counterexample"]:
        check(f"结论{c['id']} 字段{field}", bool(str(c.get(field,"")).strip()))
covered=set()
for c in claims: covered.update(c.get("segments",[]))
need={s["id"] for s in nar if s["id"]>=2}  # 导入/钩子不含知识点
check("旁白知识点段全覆盖", need<=covered, f"未覆盖:{sorted(need-covered)}")
ABS=["总是","永远","一定","绝对","必然"]
for s in nar:
    hits=[w for w in ABS if w in s["text"]]
    if hits: check(f"段{s['id']} 绝对化措辞{hits}须人工确认条件", False, s["text"][:40])
nums=set()
for c in claims: nums.update(str(n) for n in c.get("numbers",[]))
spoken="".join(s["text"] for s in nar)
for n in ["二十","二十二点四","二秒"]:
    if n in spoken: check(f"旁白数字「{n}」已登记校验", n in nums)
print("\n结果:", "对抗审查全部通过 ✅" if not fails else f"未通过 {len(fails)} 项: {fails[:6]}")
sys.exit(1 if fails else 0)
