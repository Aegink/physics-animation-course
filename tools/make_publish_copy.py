#!/usr/bin/env python3
"""发布文案生成器（G6）：每集 meta.json -> 发布文案.md（B站/抖音/视频号三版）
meta.json 字段: hook(钩子问题), points[知识点], misconception(易错点), selftest, answer
用法: python3 tools/make_publish_copy.py episodes/HS-021-平抛运动"""
import json, pathlib, sys
ep=pathlib.Path(sys.argv[1])
curr=json.loads((ep.parents[1]/"curriculum.json").read_text(encoding="utf-8"))
me=next(e for e in curr if ep.name.startswith(e["id"]))
meta=json.loads((ep/"meta.json").read_text(encoding="utf-8"))
id2t={e["id"]:e["title"] for e in curr}
pre="、".join(f"{p}《{id2t[p]}》" for p in me.get("prerequisites",[])) or "无"
stage,book,chapter,title,eid=me["stage"],me["book"],me["chapter"],me["title"],me["id"]
points="\n".join(f"· {p}" for p in meta["points"])
tags=" ".join([f"#{stage}物理",f"#{title}",f"#{chapter}","#物理动画课","#知识点讲解"])
bili_title=f"【{stage}物理】{title}：{meta['hook']}｜物理全程动画课 {eid}"
douyin_title=f"{title}：{meta['hook']}"
desc=f"""{meta['hook']}
这一集用动画把「{title}」一次讲清（{stage} · {book} · {chapter}）。

本集知识点：
{points}

易错点：{meta['misconception']}
前置知识：{pre}
自测：{meta['selftest']}（答案见置顶评论）

《物理全程动画课》初中到高中共193集，一集一个概念，动画与配音由AI辅助生成，知识点经三重校验（来源对齐/独立校验/对抗审查）。发现错误欢迎评论区指出，我们会置顶更正并发布修正版。"""
out=f"""# {eid}《{title}》发布文案

## B站
标题（直接复制）：
{bili_title}

简介（直接复制）：
{desc}

标签：{stage}物理 {title} {chapter} 物理动画课 知识点讲解 高考物理
分区：知识 → 科学科普（或校园学习）；合集：《物理全程动画课》{stage}篇
创作声明：勾选「该视频使用人工智能合成技术」

## 抖音
文案（直接复制）：
{douyin_title}
{tags}
高级设置→自主声明：勾选「内容由AI生成」

## 视频号
文案（直接复制）：
{douyin_title}
{tags}
发布时主动声明 AI 生成内容。

## 封面文案
主标题：{title}
副标题：{meta['hook']}
角标：{eid} · {stage}物理

## 置顶评论（直接复制）
自测答案：{meta['answer']}
下一集预告见合集；发现讲解错误请留言，我们置顶更正+发修正版，绝不将错就错。
"""
(ep/"发布文案.md").write_text(out,encoding="utf-8")
print(out)
