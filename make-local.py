# -*- coding: utf-8 -*-
"""把 index.html 复制成带密钥的本地运行版 index.local.html。

用法：python make-local.py
密钥来源优先级：环境变量 DS_KEY > 同目录 key.txt
生成物 index.local.html 已被 .gitignore 排除，不会被提交。
"""
import os, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "index.html"
OUT = HERE / "index.local.html"

key = os.environ.get("DS_KEY", "").strip()
if not key:
    kf = HERE / "key.txt"
    if kf.exists():
        key = kf.read_text(encoding="utf-8").strip()
if not key:
    sys.exit("没有密钥：先建 key.txt，或设置环境变量 DS_KEY")

html = SRC.read_text(encoding="utf-8")
pattern = re.compile(r'(apiKey:/s*")([^"]*)("/s*///s*本地副本专用)')
if pattern.search(html):
    html = pattern.sub(lambda m: m.group(1) + key + m.group(3), html)
else:
    old = '  apiKey:   ""   // 在这里填你自己的密钥，或打开网页点右上角「设置」填一次'
    if old not in html:
        sys.exit("找不到 apiKey 占位行，index.html 结构改了，检查一下")
    html = html.replace(
        old, '  apiKey:   "%s"   // 本地副本专用：已写入，勿提交到仓库' % key)

OUT.write_text(html, encoding="utf-8")
print("已生成 %s（密钥长度 %d）" % (OUT.name, len(key)))
