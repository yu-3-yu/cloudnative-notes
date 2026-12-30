"""CNCF 公式ページから全プロジェクト一覧を取得し、src/content/docs/cncf-all.md を生成する。
使い方: python tools/gen_cncf_list.py [確認日 YYYY-MM-DD]
標準ライブラリのみ。取得元: cncf.io/projects, /sandbox-projects, /archived-projects
"""
import html, re, sys, urllib.request, datetime, pathlib

BASE = "https://www.cncf.io"
OUT = pathlib.Path(__file__).resolve().parent.parent / "src" / "content" / "docs" / "cncf-all.md"


def fetch(path):
    req = urllib.request.Request(f"{BASE}/{path}/", headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "ignore")


def parse(s):
    out = []
    pat = r'<div class="project-item[^>]*>\s*<a href="https://www\.cncf\.io/projects/([^/"]+)/"\s*title="([^"]*)"(.*?)</div>'
    for m in re.finditer(pat, s, re.S):
        slug, title, rest = m.groups()
        title = html.unescape(title)
        mm = re.match(r"(.*) \(accepted to CNCF on ([\d/]+)\)", title)
        name, date = (mm.group(1), mm.group(2)) if mm else (title, "")
        cat = re.search(r'project-item__category">\s*(.*?)</span>', rest, re.S)
        cat = html.unescape(cat.group(1).strip()) if cat else ""
        if date:
            mo, d, y = date.split("/")
            date = f"{y}-{int(mo):02d}-{int(d):02d}"
        out.append(dict(slug=slug, name=name, date=date, cat=cat, pos=m.start()))
    return out


def table(rows, with_cat=True):
    lines = ["| プロジェクト | CNCF の分類 | 受理日 |", "|---|---|---|"]
    for r in rows:
        lines.append(f"| [{r['name']}]({BASE}/projects/{r['slug']}/) | {r['cat']} | {r['date']} |")
    return "\n".join(lines)


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
    ps = fetch("projects")
    split = ps.index("Our Incubating Projects")
    items = parse(ps)
    grad = [x for x in items if x["pos"] < split]
    inc = [x for x in items if x["pos"] >= split]
    sb = parse(fetch("sandbox-projects"))
    ar = parse(fetch("archived-projects"))
    key = lambda x: x["name"].lower()
    grad.sort(key=key); inc.sort(key=key)
    sb.sort(key=lambda x: (x["date"], x["name"].lower()), reverse=True)
    ar.sort(key=key)
    md = f"""---
title: "CNCF 全プロジェクト一覧"
---

<!-- このファイルは tools/gen_cncf_list.py が生成します。手で編集せず、スクリプトを再実行してください。 -->

CNCF の公式ページ（[Projects]({BASE}/projects/)・[Sandbox]({BASE}/sandbox-projects/)・[Archived]({BASE}/archived-projects/)）に掲載されている**全プロジェクト**です（確認日 **{day}**）。用途別の整理は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) にあります。

| 区分 | 件数 |
|---|---|
| Graduated | {len(grad)} |
| Incubating | {len(inc)} |
| Sandbox | {len(sb)} |
| Archived（終了） | {len(ar)} |
| 現役の合計（Graduated + Incubating + Sandbox） | {len(grad)+len(inc)+len(sb)} |

:::caution[件数と日付の読み方]
- 件数は上記ページに表示されたプロジェクトを**数えた結果**で、ページ自体は合計を表示していません。CNCF の 2026-11-10 の発表は「231 プロジェクト」としており、**数え方や時点の違いで一致しません**（発表時点より後の受理、集計方法の違いなどが考えられますが、原因は確認できていません）。
- 「受理日」は公式ページの「accepted to CNCF on」の表記です。**卒業日・Incubating 昇格日ではなく、CNCF に最初に受理された日**です（Tekton のように、後から移管された場合は移管日と読める表記もあります）。成熟度が変わった日付は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) の「直近の変化」を参照してください。
- 分類は CNCF のページ上の表記（英語）で、本サイトの用途別分類とは異なります。
:::

## Graduated（{len(grad)}）

{table(grad)}

## Incubating（{len(inc)}）

{table(inc)}

## Sandbox（{len(sb)}、受理日の新しい順）

{table(sb)}

## Archived（{len(ar)}）

CNCF のプロジェクトとしては終了したものです。受理日は終了日ではありません。

{table(ar)}
"""
    OUT.write_text(md, encoding="utf-8", newline="\n")
    print(f"graduated={len(grad)} incubating={len(inc)} sandbox={len(sb)} archived={len(ar)} -> {OUT}")


main()
