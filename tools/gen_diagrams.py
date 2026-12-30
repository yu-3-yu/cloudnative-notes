#!/usr/bin/env python3
"""静的 SVG の図を生成する（Python 標準ライブラリのみ・外部ツール不要）。

使い方: python tools/gen_diagrams.py   → public/diagrams/<name>.svg と <name>-dark.svg
ライト用・ダーク用の2本を出力し、サイト側の CSS で data-theme に連動して切り替える。
"""
import math
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "public" / "diagrams"

COMMON = """
svg{font-family:"Noto Sans JP","Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,sans-serif}
.t{font-size:15px}.ts{font-size:12.5px}.tg{font-size:14px;font-weight:700}.lb{font-size:13px;font-weight:700}
.n,.g,.k,.b,.q,.m,.x{stroke-width:1.6}.g{stroke-width:1.2}
.a{stroke-width:1.8;fill:none}.ad{stroke-width:1.6;fill:none;stroke-dasharray:6 5}
"""
LIGHT = """
.t{fill:#1f2430}.ts,.tg{fill:#5a6275}.lb{fill:#6b7388}
.n{fill:#fff;stroke:#b8bfd0}.g{fill:#f3f5fb;stroke:#d5d9e6}
.k{fill:#e4f4e8;stroke:#4a9a5e}.b{fill:#e3edff;stroke:#4f7be0}
.q{fill:#fff4d6;stroke:#d0a21c}.m{fill:#f0e6ff;stroke:#8a5fd0}.x{fill:#f1f2f6;stroke:#a0a6b8}
.a,.ad{stroke:#6b7388}.ah{fill:#6b7388}.ll{stroke:#c3c8d6;stroke-width:1.2;stroke-dasharray:4 4}
.alt{fill:none;stroke:#b8bfd0;stroke-width:1.3}
"""
DARK = """
.t{fill:#e8eaf2}.ts,.tg{fill:#a4abbf}.lb{fill:#9aa2b8}
.n{fill:#262b3a;stroke:#4b536b}.g{fill:#1d2130;stroke:#383e54}
.k{fill:#1f3a2a;stroke:#5fb878}.b{fill:#1f2f55;stroke:#6f95ee}
.q{fill:#4a3e17;stroke:#e0b73a}.m{fill:#33274f;stroke:#a984e6}.x{fill:#2a2e3d;stroke:#6b738c}
.a,.ad{stroke:#9aa2b8}.ah{fill:#9aa2b8}.ll{stroke:#4b536b;stroke-width:1.2;stroke-dasharray:4 4}
.alt{fill:none;stroke:#4b536b;stroke-width:1.3}
"""


def tw(s):
    """テキスト幅の概算（全角 15.5px・半角 8.4px）。"""
    return max(
        (sum(15.5 if ord(c) > 0x2E80 or c in "（）「」・→＋" else 8.4 for c in ln) for ln in s.split("\n")),
        default=0,
    )


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, []

    # ---- 部品 ----
    def text(self, x, y, s, cls="t", anchor="middle"):
        lines = s.split("\n")
        lh = 19
        y0 = y - (len(lines) - 1) * lh / 2 + 5
        for i, ln in enumerate(lines):
            self.p.append(f'<text x="{x}" y="{y0 + i * lh}" class="{cls}" text-anchor="{anchor}">{escape(ln)}</text>')

    def box(self, x, y, w, h, s, cls="n", sub=None, r=10):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"/>')
        if sub:
            n = sub.count("\n") + 1
            self.text(x + w / 2, y + h / 2 - 9.5 * n, s)
            self.text(x + w / 2, y + h / 2 + 12.5, sub, "ts")
        else:
            self.text(x + w / 2, y + h / 2, s)

    def group(self, x, y, w, h, title):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" class="g"/>')
        self.text(x + 16, y + 22, title, "tg", "start")

    def diamond(self, cx, cy, hw, hh, s, cls="q"):
        pts = f"{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}"
        self.p.append(f'<polygon points="{pts}" class="{cls}"/>')
        self.text(cx, cy, s)

    def pill(self, x, y, w, h, s, cls="x"):
        self.box(x, y, w, h, s, cls, r=h / 2)

    def cyl(self, x, y, w, h, s, cls="n"):
        e = 9
        self.p.append(
            f'<path d="M{x},{y + e} v{h - 2 * e} a{w / 2},{e} 0 0 0 {w},0 v{-(h - 2 * e)} '
            f'a{w / 2},{e} 0 0 0 {-w},0 a{w / 2},{e} 0 0 0 {w},0" class="{cls}"/>')
        self.text(x + w / 2, y + h / 2 + 4, s)

    def line(self, pts, dashed=False, head=True, both=False):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        self.p.append(f'<path d="{d}" class="{"ad" if dashed else "a"}"/>')
        if head:
            self._head(pts[-2], pts[-1])
        if both:
            self._head(pts[1], pts[0])

    def _head(self, p0, p1):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        n = math.hypot(dx, dy) or 1
        ux, uy = dx / n, dy / n
        s = 9
        bx, by = p1[0] - ux * s, p1[1] - uy * s
        l = (bx - uy * s * 0.55, by + ux * s * 0.55)
        r = (bx + uy * s * 0.55, by - ux * s * 0.55)
        self.p.append(f'<polygon points="{p1[0]},{p1[1]} {l[0]:.1f},{l[1]:.1f} {r[0]:.1f},{r[1]:.1f}" class="ah"/>')

    def label(self, x, y, s, anchor="middle"):
        self.text(x, y, s, "lb", anchor)

    # ---- シーケンス図 ----
    def lifeline(self, x, y0, y1):
        self.p.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" class="ll"/>')

    def msg(self, x1, x2, y, s, dashed=False):
        self.line([(x1, y), (x2, y)], dashed=dashed)
        self.label((x1 + x2) / 2, y - 9, s)

    def altbox(self, x, y, w, h, tag):
        self.p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="alt"/>')
        self.text(x + 10, y + 16, tag, "lb", "start")

    def save(self, name, title):
        OUT.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.p)
        for suffix, theme in (("", LIGHT), ("-dark", DARK)):
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                   f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
                   f'<style>{COMMON}{theme}</style>\n{body}\n</svg>\n')
            (OUT / f"{name}{suffix}.svg").write_text(svg, encoding="utf-8")


# ---------------------------------------------------------------------------
# 自動レイアウト（隣接する層どうしの辺だけを持つ DAG 向け）
# ---------------------------------------------------------------------------
def auto(nodes, edges, direction="LR"):
    """nodes: {id: dict(t=ラベル, cls='n', shape='box'|'cyl'|'pill', sub=None)}
    edges: [(a, b, ラベル|None, 破線?)]"""
    ids = list(nodes)
    size = {}
    for i, n in nodes.items():
        lines = n["t"].count("\n") + 1
        w = max(120, tw(n["t"]) + 40)
        if n.get("sub"):
            w = max(w, tw(n["sub"]) * 0.82 + 40)
            lines += n["sub"].count("\n") + 1
        h = max(54, lines * 19 + 26)
        if n.get("shape") == "cyl":
            h = max(h, 64)
        size[i] = (w, h)
    layer = {i: 0 for i in ids}
    for _ in range(len(ids)):
        for a, b, *_ in edges:
            layer[b] = max(layer[b], layer[a] + 1)
    for a, b, *_ in edges:
        assert layer[b] == layer[a] + 1, f"隣接しない辺: {a}->{b}"
    nl = max(layer.values()) + 1
    cols = [[i for i in ids if layer[i] == l] for l in range(nl)]
    pos = {}
    M = 24
    gaps = []
    for l in range(nl - 1):
        lw = [tw(e[2]) for e in edges if e[2] and layer[e[0]] == l]
        gaps.append(max(64, (max(lw) + 40) if lw else 64))
    colw = [max(size[i][0] for i in c) for c in cols]
    colh = [sum(size[i][1] for i in c) + 26 * (len(c) - 1) for c in cols]
    H = max(colh)
    x = M
    for l, c in enumerate(cols):
        y = M + (H - colh[l]) / 2
        for i in c:
            w, h = size[i]
            pos[i] = (x + (colw[l] - w) / 2, y)
            y += h + 26
        x += colw[l] + (gaps[l] if l < nl - 1 else 0)
    s = Svg(x + M, H + 2 * M)
    for i, n in nodes.items():
        x, y = pos[i]
        w, h = size[i]
        shape = n.get("shape", "box")
        if shape == "cyl":
            s.cyl(x, y, w, h, n["t"], n.get("cls", "n"))
        elif shape == "pill":
            s.pill(x, y, w, h, n["t"], n.get("cls", "x"))
        else:
            s.box(x, y, w, h, n["t"], n.get("cls", "n"), n.get("sub"))
    for a, b, lab, dashed in edges:
        (ax, ay), (aw, ah) = pos[a], size[a]
        (bx, by), (bw, bh) = pos[b], size[b]
        sx, sy, tx, ty = ax + aw, ay + ah / 2, bx, by + bh / 2
        if abs(sy - ty) < 2:
            pts = [(sx, sy), (tx, ty)]
        else:
            mx = sx + 22
            pts = [(sx, sy), (mx, sy), (mx, ty), (tx, ty)]
        s.line(pts, dashed)
        if lab:
            s.label((pts[-2][0] + tx) / 2, ty - 9, lab)
    return s


def N(t, cls="n", shape="box", sub=None):
    return dict(t=t, cls=cls, shape=shape, sub=sub)


# ---------------------------------------------------------------------------
# 手配置の図
# ---------------------------------------------------------------------------
def overview():
    s = Svg(960, 560)
    s.group(20, 20, 920, 120, "開発者体験")
    s.box(60, 56, 380, 66, "プラットフォームエンジニアリング", "b", "Backstage（Incubating）")
    s.box(520, 56, 380, 66, "GitOps", "b", "Argo・Flux（Graduated）")
    s.group(20, 180, 920, 200, "実行基盤")
    s.box(50, 218, 180, 130, "Kubernetes", "k", "v1.38（2026-12）")
    s.box(270, 218, 190, 130, "ネットワーク", "n", "Gateway API\nCilium・Istio ambient")
    s.box(490, 218, 210, 130, "AI 基盤", "n", "DRA・Kubeflow\nKServe・llm-d")
    s.box(730, 218, 180, 130, "VM・エッジ", "n", "KubeVirt・KubeEdge")
    s.group(20, 420, 920, 120, "横断")
    s.box(60, 456, 250, 66, "可観測性", "m", "OpenTelemetry（Graduated）")
    s.box(355, 456, 250, 66, "セキュリティ", "m", "Kyverno・Falco・SPIFFE")
    s.box(650, 456, 250, 66, "データ", "m", "CloudNativePG・Strimzi・Rook")
    s.line([(480, 140), (480, 180)])
    s.line([(480, 420), (480, 380)], dashed=True)
    return s


def decision():
    s = Svg(1180, 700)
    s.pill(20, 40, 110, 44, "開始")
    s.line([(130, 62), (150, 62)])
    s.diamond(260, 62, 110, 44, "少人数・要件が\n未確定?")
    s.line([(370, 62), (440, 62)]); s.label(405, 52, "はい")
    s.box(440, 38, 190, 48, "モジュラーモノリス", "k")
    s.line([(260, 106), (260, 168)]); s.label(285, 140, "いいえ", "start")
    s.diamond(260, 212, 110, 44, "チーム別に独立して\nデプロイしたい?")
    s.line([(370, 212), (440, 212)]); s.label(405, 202, "はい")
    s.box(440, 188, 190, 48, "マイクロサービス", "b")
    s.line([(260, 256), (260, 318)]); s.label(285, 292, "いいえ", "start")
    s.box(165, 318, 190, 48, "モジュラーモノリスのまま", "k")
    s.line([(535, 236), (535, 300)])
    s.diamond(535, 344, 100, 44, "即時の応答が\n必須?")
    s.line([(635, 344), (720, 344)]); s.label(678, 334, "はい")
    s.box(720, 316, 230, 56, "同期 API\n＋ サーキットブレーカー", "n")
    s.line([(535, 388), (535, 450)]); s.label(560, 424, "いいえ", "start")
    s.box(430, 450, 210, 56, "キューイング /\nイベント駆動", "b")
    s.line([(640, 478), (720, 478)])
    s.diamond(835, 478, 115, 46, "読み書きの負荷や\nモデルが大きく違う?")
    s.line([(950, 478), (990, 478)]); s.label(970, 468, "はい")
    s.box(990, 454, 170, 48, "CQRS", "m")
    s.line([(835, 524), (835, 568)]); s.label(860, 548, "いいえ", "start")
    s.diamond(835, 612, 115, 44, "サービスを跨ぐ\n整合が必要?")
    s.line([(950, 612), (990, 612)]); s.label(970, 602, "はい")
    s.box(990, 588, 170, 48, "Saga ＋ Outbox", "m")
    s.line([(720, 612), (660, 612)]); s.label(690, 602, "いいえ")
    s.box(470, 590, 190, 44, "現状維持", "x")
    return s


def microservices():
    s = Svg(940, 400)
    s.box(20, 190, 110, 52, "クライアント", "x")
    s.line([(130, 216), (170, 216)])
    s.box(170, 190, 130, 52, "API ゲートウェイ", "b")
    s.box(330, 56, 570, 44, "メッセージ基盤（イベント）", "q")
    for name, x in [("注文", 330), ("在庫", 530), ("決済", 730)]:
        s.box(x, 190, 150, 52, f"{name}サービス", "k")
        s.line([(x + 75, 190), (x + 75, 100)], dashed=True, both=True)
        s.cyl(x + 20, 310, 110, 54, f"{name} DB")
        s.line([(x + 105, 242), (x + 105, 310)])
        s.line([(x + 30, 276), (x + 30, 242)])
    s.line([(235, 242), (235, 276)], head=False)
    s.line([(235, 276), (760, 276)], head=False)
    s.text(250, 296, "同期呼び出し", "ts", "start")
    s.text(840, 120, "非同期イベント", "ts")
    return s


def ai_overview():
    s = Svg(960, 560)
    s.group(20, 20, 200, 220, "アプリ / エージェント")
    s.box(40, 56, 160, 48, "エージェント", "x")
    s.box(40, 150, 160, 48, "RAG アプリ", "x")
    s.group(260, 20, 220, 340, "推論")
    s.box(280, 56, 180, 56, "推論ゲートウェイ", "q", "Gateway API")
    s.box(280, 136, 180, 44, "KServe", "b")
    s.box(280, 204, 180, 56, "llm-d", "b", "分散推論")
    s.box(280, 284, 180, 56, "推論エンジン", "b", "vLLM など")
    for y0, y1 in [(112, 136), (180, 204), (260, 284)]:
        s.line([(370, y0), (370, y1)])
    s.line([(200, 72), (280, 72)])
    s.line([(200, 174), (240, 174), (240, 100), (280, 100)])
    s.group(520, 20, 300, 340, "学習・バッチ")
    s.box(560, 56, 220, 48, "Kubeflow", "m")
    s.box(540, 136, 120, 48, "Volcano /\nKueue", "m")
    s.box(690, 136, 110, 48, "KubeRay", "m")
    s.line([(600, 104), (600, 136)])
    s.group(20, 400, 920, 140, "アクセラレータ")
    s.box(410, 436, 170, 52, "DRA", "k")
    s.box(620, 436, 130, 52, "HAMi", "k")
    s.cyl(800, 428, 120, 68, "GPU / NPU")
    s.line([(370, 340), (370, 380), (450, 380), (450, 436)])
    s.line([(600, 184), (600, 380), (540, 380), (540, 436)])
    s.line([(745, 184), (745, 380), (600, 380)], head=False)
    s.line([(750, 462), (800, 462)], dashed=True); s.label(775, 450, "共有")
    s.line([(495, 488), (495, 520), (860, 520), (860, 496)])
    return s


def data_decision():
    s = Svg(1080, 580)
    s.pill(20, 40, 130, 44, "データの置き場")
    s.line([(150, 62), (170, 62)])
    s.diamond(290, 62, 120, 46, "マネージドサービスで\n要件を満たせる?")
    s.line([(410, 62), (480, 62)]); s.label(445, 52, "はい")
    s.box(480, 36, 230, 52, "マネージド DB を使う", "k")
    s.line([(290, 108), (290, 168)]); s.label(315, 142, "いいえ", "start")
    s.diamond(290, 214, 130, 46, "オンプレ・主権・可搬性が\n必須?")
    s.line([(420, 214), (480, 214)]); s.label(450, 204, "はい")
    s.box(480, 188, 250, 52, "Operator で K8s 上に載せる", "b")
    s.line([(290, 260), (290, 330)]); s.label(315, 300, "いいえ", "start")
    s.box(185, 330, 210, 52, "マネージド DB を使う", "k")
    s.line([(605, 240), (605, 300)])
    s.diamond(605, 350, 100, 50, "データ種別は?")
    rows = [("リレーショナル", "CloudNativePG / Vitess", 270), ("KV・分散ストア", "TiKV", 336),
            ("ストリーム", "Strimzi / NATS", 402), ("ブロック・ファイル", "Rook / Longhorn", 468)]
    for cat, prod, y in rows:
        s.line([(705, 350), (740, 350), (740, y + 28), (780, y + 28)])
        s.box(780, y, 270, 56, cat, "m", prod)
    return s


def data_mesh():
    s = Svg(1000, 320)
    for name, y in [("ドメイン A", 20), ("ドメイン B", 170)]:
        s.group(20, y, 340, 120, name)
        s.cyl(44, y + 44, 100, 56, "業務 DB")
        s.box(200, y + 44, 140, 56, "データプロダクト", "b")
        s.line([(144, y + 72), (200, y + 72)])
    s.box(470, 100, 230, 100, "カタログ・品質・\nアクセス制御", "q")
    s.line([(340, 92), (405, 92), (405, 130), (470, 130)])
    s.line([(340, 242), (405, 242), (405, 170), (470, 170)])
    s.box(790, 120, 180, 60, "分析 / AI 利用者", "x")
    s.line([(700, 150), (790, 150)])
    return s


def gitops():
    s = Svg(960, 300)
    s.box(20, 62, 110, 52, "開発者", "x")
    s.line([(130, 88), (190, 88)]); s.label(160, 78, "PR")
    s.cyl(190, 50, 150, 76, "Git\n宣言的な状態")
    s.line([(340, 88), (410, 88)])
    s.box(410, 62, 150, 52, "Argo / Flux", "b")
    s.line([(560, 88), (640, 88)]); s.label(600, 78, "同期")
    s.box(640, 62, 130, 52, "クラスタ", "k")
    s.line([(705, 114), (705, 160), (520, 160), (520, 114)], dashed=True)
    s.label(612, 150, "ドリフト検知")
    s.line([(440, 114), (440, 200)])
    s.box(340, 200, 200, 56, "カナリア", "q", "5% → 25% → 100%")
    s.line([(540, 228), (690, 228)]); s.label(615, 218, "メトリクス悪化")
    s.box(690, 202, 210, 52, "自動ロールバック", "x")
    return s


def reliability():
    s = Svg(1110, 220)
    items = ["SLO を定義", "OTel で計測", "SLO ベースの\nアラート", "ランブック /\n自動復旧", "カオス実験で\n検証"]
    for i, t in enumerate(items):
        x = 20 + i * 220
        s.box(x, 40, 170, 60, t, "k" if i == 0 else "n")
        if i < 4:
            s.line([(x + 170, 70), (x + 220, 70)])
    s.line([(985, 100), (985, 160), (105, 160), (105, 100)], dashed=True)
    s.label(545, 150, "検証結果で SLO を見直す")
    return s


def monolith():
    s = Svg(760, 300)
    s.box(20, 124, 110, 52, "クライアント", "x")
    s.line([(130, 150), (180, 150)])
    s.group(180, 30, 380, 240, "アプリケーション（1デプロイ）")
    s.box(205, 125, 140, 50, "注文モジュール", "k")
    s.box(395, 70, 140, 50, "在庫モジュール", "k")
    s.box(395, 180, 140, 50, "決済モジュール", "k")
    s.line([(345, 150), (370, 150), (370, 95), (395, 95)])
    s.line([(370, 150), (370, 205), (395, 205)])
    s.line([(560, 150), (620, 150)])
    s.cyl(620, 120, 100, 60, "DB")
    return s


def cqrs():
    s = Svg(1090, 340)
    s.box(20, 150, 110, 52, "ユーザー", "x")
    s.line([(130, 176), (180, 176), (180, 86), (230, 86)])
    s.label(172, 130, "コマンド", "end")
    s.box(230, 60, 150, 52, "書き込みモデル", "b")
    s.line([(380, 86), (440, 86)])
    s.cyl(440, 50, 130, 72, "書き込み DB")
    s.line([(570, 86), (700, 86)], dashed=True); s.label(635, 74, "イベント / CDC")
    s.box(700, 60, 150, 52, "プロジェクション", "m")
    s.line([(850, 86), (910, 86)])
    s.cyl(910, 50, 130, 72, "読み取り DB")
    s.line([(130, 176), (180, 176), (180, 266), (230, 266)])
    s.label(172, 232, "クエリ", "end")
    s.box(230, 240, 150, 52, "読み取りモデル", "b")
    s.line([(380, 266), (975, 266), (975, 122)])
    return s


def saga():
    s = Svg(720, 380)
    xs = {"注文": 120, "在庫": 360, "決済": 600}
    for n, x in xs.items():
        s.box(x - 65, 20, 130, 44, n, "k")
        s.lifeline(x, 64, 350)
    s.msg(xs["注文"], xs["在庫"], 112, "在庫引当")
    s.msg(xs["在庫"], xs["注文"], 162, "成功", True)
    s.msg(xs["注文"], xs["決済"], 212, "決済")
    s.msg(xs["決済"], xs["注文"], 262, "失敗", True)
    s.msg(xs["注文"], xs["在庫"], 322, "補償: 引当取消")
    return s


def breaker():
    s = Svg(760, 330)
    s.p.append('<circle cx="28" cy="68" r="7" class="ah"/>')
    s.line([(35, 68), (60, 68)])
    s.box(60, 40, 150, 56, "Closed", "k", "通常（通す）")
    s.box(550, 40, 150, 56, "Open", "x", "遮断")
    s.box(305, 230, 150, 56, "Half-Open", "q", "試行")
    s.line([(210, 68), (550, 68)]); s.label(380, 58, "失敗率がしきい値を超える")
    s.line([(650, 96), (650, 266), (455, 266)]); s.label(655, 190, "待機時間が経過", "start")
    s.line([(455, 240), (575, 240), (575, 96)]); s.label(568, 190, "試行失敗", "end")
    s.line([(305, 258), (135, 258), (135, 96)]); s.label(128, 190, "試行成功", "end")
    return s


def sec_layers():
    s = Svg(1100, 420)
    s.group(20, 20, 230, 380, "ビルド・供給")
    for i, t in enumerate(["ソース", "CI", "署名・SBOM・来歴", "レジストリ"]):
        y = 60 + i * 80
        s.box(40, y, 190, 44, t, "n")
        if i < 3:
            s.line([(135, y + 44), (135, y + 80)])
    s.group(290, 20, 230, 380, "デプロイ時")
    s.box(310, 190, 190, 64, "Admission /\nポリシー検証", "q")
    s.line([(230, 322), (270, 322), (270, 222), (310, 222)])
    s.group(560, 20, 250, 380, "実行時")
    s.box(590, 60, 190, 56, "ワークロード", "k")
    s.line([(500, 222), (530, 222), (530, 88), (590, 88)])
    s.line([(578, 88), (578, 322)], head=False)
    for y, t in [(160, "ワークロード ID / mTLS"), (230, "ランタイム検知"), (300, "ネットワークポリシー")]:
        s.box(590, y, 190, 44, t, "n")
        s.line([(578, y + 22), (590, y + 22)], head=False)
    s.group(850, 20, 230, 380, "データ・鍵")
    s.box(870, 100, 190, 48, "シークレット管理", "m")
    s.box(870, 220, 190, 64, "暗号化 /\n機密コンピューティング", "m")
    s.line([(780, 88), (820, 88), (820, 124), (870, 124)])
    s.line([(820, 124), (820, 252), (870, 252)])
    return s


def supply_seq():
    s = Svg(960, 450)
    xs = [("CI", 110, 120), ("レジストリ", 330, 130), ("Kubernetes API", 570, 170), ("Admission\n(Kyverno / OPA)", 830, 170)]
    for t, x, w in xs:
        s.box(x - w / 2, 20, w, 50, t, "b" if "Adm" in t else "n")
        s.lifeline(x, 70, 430)
    ci, rg, api, adm = 110, 330, 570, 830
    s.msg(ci, rg, 120, "イメージ + 署名 + SBOM")
    s.msg(ci, api, 172, "デプロイ要求")
    s.msg(api, adm, 224, "検証依頼")
    s.msg(adm, rg, 276, "署名・来歴を確認")
    s.altbox(480, 306, 430, 120, "alt")
    s.text(560, 322, "検証 OK", "lb", "start")
    s.msg(adm, api, 356, "許可", True)
    s.p.append('<line x1="480" y1="376" x2="910" y2="376" class="ll"/>')
    s.text(560, 392, "未署名・改ざん", "lb", "start")
    s.msg(adm, api, 416, "拒否", True)
    return s


def spiffe():
    s = Svg(830, 300)
    s.box(320, 20, 180, 62, "SPIRE", "b", "ID 発行")
    s.box(80, 190, 200, 64, "サービス A", "k", "SPIFFE ID")
    s.box(520, 190, 240, 64, "サービス B", "k", "SPIFFE ID")
    s.line([(280, 222), (520, 222)]); s.label(400, 212, "mTLS")
    s.line([(360, 82), (360, 140), (180, 140), (180, 190)], dashed=True); s.label(270, 130, "SVID 発行")
    s.line([(460, 82), (460, 140), (600, 140), (600, 190)], dashed=True); s.label(530, 130, "SVID 発行")
    s.box(660, 20, 150, 44, "認可ポリシー", "q")
    s.line([(735, 64), (735, 190)], dashed=True)
    return s


# ---------------------------------------------------------------------------
# 自動レイアウトの図
# ---------------------------------------------------------------------------
def ai_gateway():
    return auto(
        {"C": N("クライアント", "x"), "G": N("Gateway API", "q", sub="認証・レート制限"),
         "R": N("モデル別\nルーティング", "q"),
         "M1": N("KServe: モデル A", "b"), "M2": N("KServe: モデル B", "b"),
         "G1": N("GPU プール", shape="cyl"), "G2": N("GPU プール", shape="cyl")},
        [("C", "G", None, False), ("G", "R", None, False), ("R", "M1", None, False), ("R", "M2", None, False),
         ("M1", "G1", None, False), ("M2", "G2", None, False)])


def ai_batch():
    return auto(
        {"U": N("データサイエンティスト", "x"), "Q": N("キュー", "q", sub="クォータ・優先度"),
         "S": N("ギャング・\nスケジューラ", "b"), "J": N("分散学習ジョブ", "k", sub="全ワーカー同時起動"),
         "G": N("GPU", shape="cyl")},
        [("U", "Q", None, False), ("Q", "S", None, False), ("S", "J", None, False), ("J", "G", None, False)])


def ai_agent():
    return auto(
        {"AG": N("エージェント", "x"), "GW": N("ツールゲートウェイ", "q", sub="認証・認可・監査"),
         "SBX": N("隔離実行環境", "m"), "LLM": N("推論基盤", "b"),
         "T": N("社内 API / ツール", "n"), "OBS": N("可観測性", shape="cyl")},
        [("AG", "GW", None, False), ("AG", "SBX", None, False), ("AG", "LLM", None, False),
         ("GW", "T", None, False), ("GW", "OBS", "OTel", True)])


def maturity():
    return auto(
        {"S": N("Sandbox", "x", sub="初期・実験的"), "I": N("Incubating", "b", sub="採用が広がり本番利用あり"),
         "G": N("Graduated", "k", sub="成熟・審査済み")},
        [("S", "I", None, False), ("I", "G", None, False)])


def db_operator():
    return auto(
        {"U": N("利用者", "x"), "OP": N("Operator", "b", sub="CloudNativePG など"),
         "P": N("Primary", shape="cyl"), "R1": N("Replica", shape="cyl"), "R2": N("Replica", shape="cyl"),
         "O": N("オブジェクト\nストレージ", shape="cyl")},
        [("U", "OP", "Cluster CR", False), ("OP", "P", None, False), ("OP", "R1", None, False),
         ("OP", "R2", None, False), ("P", "O", "継続バックアップ", False)])


def cdc():
    return auto(
        {"A": N("アプリ", "x"), "D": N("DB", shape="cyl"), "K": N("Kafka", "q", "cyl", "Strimzi で運用"),
         "C1": N("検索インデックス", "b"), "C2": N("分析基盤", "b"), "C3": N("他サービス", "b")},
        [("A", "D", None, False), ("D", "K", "変更ログ（CDC）", False), ("K", "C1", None, False),
         ("K", "C2", None, False), ("K", "C3", None, False)])


def platform():
    return auto(
        {"DEV": N("開発チーム", "x"), "PLAT": N("プラットフォーム\nチーム", "x"),
         "PO": N("ポータル / テンプレート", "b", sub="Backstage"),
         "API": N("宣言的 API", "b", sub="Crossplane"), "CD": N("GitOps", "b"),
         "CL": N("クラウドリソース", shape="cyl")},
        [("DEV", "PO", None, False), ("PLAT", "PO", "標準・ガードレール", True),
         ("PO", "API", None, False), ("PO", "CD", None, False), ("API", "CL", None, False)])


def queue():
    return auto(
        {"P": N("Producer", "x"), "Q": N("キュー", "q"), "W1": N("Worker 1", "b"), "W2": N("Worker 2", "b"),
         "D": N("デッドレターキュー", "x")},
        [("P", "Q", None, False), ("Q", "W1", None, False), ("Q", "W2", None, False), ("Q", "D", "失敗", True)])


def pubsub():
    return auto(
        {"S": N("注文サービス", "x"), "T": N("トピック", "q"), "A": N("在庫", "b"), "B": N("通知", "b"),
         "C": N("分析", "b")},
        [("S", "T", "注文確定", False), ("T", "A", None, False), ("T", "B", None, False), ("T", "C", None, False)])


def event_sourcing():
    return auto(
        {"C": N("コマンド", "x"), "A": N("集約", "b"), "E": N("イベントストア", "q", "cyl"),
         "R": N("再生", "n"), "P": N("プロジェクション", "m"), "S": N("現在の状態", "k")},
        [("C", "A", None, False), ("A", "E", None, False), ("E", "R", None, False), ("E", "P", None, False),
         ("R", "S", None, False)])


def strangler():
    return auto(
        {"C": N("クライアント", "x"), "F": N("ファサード / プロキシ", "q"),
         "N": N("新サービス", "k"), "L": N("レガシー", "x")},
        [("C", "F", None, False), ("F", "N", "移行済み", False), ("F", "L", "未移行", False)])


def agent_security():
    return auto(
        {"AG": N("AI エージェント", "x"), "GW": N("ポリシー /\n認可ゲート", "q"), "SB": N("サンドボックス", "m"),
         "T1": N("ツール A", "b"), "T2": N("ツール B", "b"), "AU": N("監査ログ", shape="cyl")},
        [("AG", "GW", None, False), ("AG", "SB", "隔離", True), ("GW", "T1", None, False),
         ("GW", "T2", None, False), ("GW", "AU", "全操作", True)])


DIAGRAMS = {
    "overview": (overview, "クラウドネイティブの全体像"),
    "decision-flow": (decision, "アーキテクチャ選定フロー"),
    "microservices": (microservices, "マイクロサービス構成"),
    "ai-overview": (ai_overview, "AI 基盤の全体構成"),
    "ai-gateway": (ai_gateway, "推論ゲートウェイとモデルサービング"),
    "ai-batch": (ai_batch, "バッチ学習のキューイング"),
    "ai-agent": (ai_agent, "AI エージェントのプラットフォーム"),
    "cncf-maturity": (maturity, "CNCF の成熟度の段階"),
    "data-decision": (data_decision, "データの置き場の判断フロー"),
    "data-operator": (db_operator, "DB Operator の構成"),
    "data-cdc": (cdc, "CDC とイベントストリーミング"),
    "data-mesh": (data_mesh, "データメッシュの構成"),
    "ops-gitops": (gitops, "GitOps とプログレッシブデリバリー"),
    "ops-platform": (platform, "プラットフォームエンジニアリング"),
    "ops-reliability": (reliability, "信頼性の基本セット"),
    "pat-monolith": (monolith, "モジュラーモノリス"),
    "pat-queue": (queue, "キューイング"),
    "pat-pubsub": (pubsub, "イベント駆動（Pub/Sub）"),
    "pat-cqrs": (cqrs, "CQRS"),
    "pat-eventsourcing": (event_sourcing, "Event Sourcing"),
    "pat-saga": (saga, "Saga（補償処理）"),
    "pat-strangler": (strangler, "ストラングラーフィグ"),
    "pat-breaker": (breaker, "サーキットブレーカーの状態遷移"),
    "sec-layers": (sec_layers, "セキュリティの守る層"),
    "sec-supplychain": (supply_seq, "供給網の検証を Admission で強制する流れ"),
    "sec-spiffe": (spiffe, "ワークロード ID とゼロトラスト"),
    "sec-agent": (agent_security, "AI エージェントのセキュリティ"),
}

if __name__ == "__main__":
    for name, (fn, title) in DIAGRAMS.items():
        fn().save(name, title)
    print(f"generated {len(DIAGRAMS)} diagrams x 2 themes -> {OUT}")
