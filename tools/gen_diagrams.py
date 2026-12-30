#!/usr/bin/env python3
"""静的 SVG の構成図を生成する（外部ツール不要）。

使い方: python tools/gen_diagrams.py   → docs/assets/diagrams/*.svg
ライト/ダークは SVG 内の prefers-color-scheme で切り替わる（OS 設定に追従）。
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets" / "diagrams"

CSS = """
svg{font-family:"Noto Sans JP","Hiragino Sans","Yu Gothic UI","Yu Gothic",Meiryo,sans-serif}
.t{fill:#1f2430;font-size:15px}
.ts{fill:#5a6275;font-size:12.5px}
.tg{fill:#5a6275;font-size:14px;font-weight:700}
.n{fill:#ffffff;stroke:#b8bfd0;stroke-width:1.5}
.g{fill:#f3f5fb;stroke:#d5d9e6;stroke-width:1.2}
.k{fill:#e4f4e8;stroke:#4a9a5e;stroke-width:1.6}
.b{fill:#e3edff;stroke:#4f7be0;stroke-width:1.6}
.q{fill:#fff4d6;stroke:#d0a21c;stroke-width:1.6}
.m{fill:#f0e6ff;stroke:#8a5fd0;stroke-width:1.6}
.x{fill:#f1f2f6;stroke:#a0a6b8;stroke-width:1.5}
.a{stroke:#6b7388;stroke-width:1.8;fill:none}
.ad{stroke:#6b7388;stroke-width:1.6;fill:none;stroke-dasharray:6 5}
.ah{fill:#6b7388}
.lb{fill:#6b7388;font-size:13px;font-weight:700}
@media (prefers-color-scheme: dark){
.t{fill:#e8eaf2}.ts{fill:#a4abbf}.tg{fill:#a4abbf}
.n{fill:#262b3a;stroke:#4b536b}.g{fill:#1d2130;stroke:#383e54}
.k{fill:#1f3a2a;stroke:#5fb878}.b{fill:#1f2f55;stroke:#6f95ee}
.q{fill:#4a3e17;stroke:#e0b73a}.m{fill:#33274f;stroke:#a984e6}
.x{fill:#2a2e3d;stroke:#6b738c}
.a,.ad{stroke:#9aa2b8}.ah{fill:#9aa2b8}.lb{fill:#9aa2b8}
}
"""


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.p = w, h, []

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
        import math
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        n = math.hypot(dx, dy) or 1
        ux, uy = dx / n, dy / n
        s = 9
        bx, by = p1[0] - ux * s, p1[1] - uy * s
        l = (bx - uy * s * 0.55, by + ux * s * 0.55)
        r = (bx + uy * s * 0.55, by - ux * s * 0.55)
        self.p.append(f'<polygon points="{p1[0]},{p1[1]} {l[0]:.1f},{l[1]:.1f} {r[0]:.1f},{r[1]:.1f}" class="ah"/>')

    def label(self, x, y, s):
        self.text(x, y, s, "lb")

    def save(self, name, title):
        OUT.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.p)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
               f'aria-label="{escape(title)}"><title>{escape(title)}</title><style>{CSS}</style>\n{body}\n</svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8")


def overview():
    s = Svg(960, 560)
    # 開発者体験
    s.group(20, 20, 920, 120, "開発者体験")
    s.box(60, 56, 380, 66, "プラットフォームエンジニアリング", "b", "Backstage（Incubating）")
    s.box(520, 56, 380, 66, "GitOps", "b", "Argo・Flux（Graduated）")
    # 実行基盤
    s.group(20, 180, 920, 200, "実行基盤")
    s.box(50, 218, 180, 130, "Kubernetes", "k", "v1.36（2026-04）")
    s.box(270, 218, 190, 130, "ネットワーク", "n", "Gateway API\nCilium・Istio ambient")
    s.box(490, 218, 210, 130, "AI 基盤", "n", "DRA・Kubeflow\nKServe・llm-d")
    s.box(730, 218, 180, 130, "VM・エッジ", "n", "KubeVirt・KubeEdge")
    # 横断
    s.group(20, 420, 920, 120, "横断")
    s.box(60, 456, 250, 66, "可観測性", "m", "OpenTelemetry（Graduated）")
    s.box(355, 456, 250, 66, "セキュリティ", "m", "Kyverno・Falco・SPIFFE")
    s.box(650, 456, 250, 66, "データ", "m", "CloudNativePG・Strimzi・Rook")
    # 矢印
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
    s.line([(260, 106), (260, 168)]); s.label(285, 140, "いいえ")
    s.diamond(260, 212, 110, 44, "チーム別に独立して\nデプロイしたい?")
    s.line([(370, 212), (440, 212)]); s.label(405, 202, "はい")
    s.box(440, 188, 190, 48, "マイクロサービス", "b")
    s.line([(260, 256), (260, 318)]); s.label(285, 292, "いいえ")
    s.box(165, 318, 190, 48, "モジュラーモノリスのまま", "k")
    s.line([(535, 236), (535, 300)])
    s.diamond(535, 344, 100, 44, "即時の応答が\n必須?")
    s.line([(635, 344), (720, 344)]); s.label(678, 334, "はい")
    s.box(720, 316, 230, 56, "同期 API\n＋ サーキットブレーカー", "n")
    s.line([(535, 388), (535, 450)]); s.label(560, 424, "いいえ")
    s.box(430, 450, 210, 56, "キューイング /\nイベント駆動", "b")
    s.line([(640, 478), (720, 478)])
    s.diamond(835, 478, 115, 46, "読み書きの負荷や\nモデルが大きく違う?")
    s.line([(950, 478), (990, 478)]); s.label(970, 468, "はい")
    s.box(990, 454, 170, 48, "CQRS", "m")
    s.line([(835, 524), (835, 568)]); s.label(860, 548, "いいえ")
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
    # メッセージ基盤
    s.box(330, 56, 570, 44, "メッセージ基盤（イベント）", "q")
    svc = [("注文", 330), ("在庫", 530), ("決済", 730)]
    for name, x in svc:
        s.box(x, 190, 150, 52, f"{name}サービス", "k")
        s.line([(x + 75, 190), (x + 75, 100)], dashed=True, both=True)
        s.cyl(x + 20, 310, 110, 54, f"{name} DB")
        s.line([(x + 105, 242), (x + 105, 310)])
        s.line([(x + 30, 276), (x + 30, 242)])
    # ゲートウェイ → 各サービス（下の幹線）
    s.line([(235, 242), (235, 276)], head=False)
    s.line([(235, 276), (360, 276)], head=False)
    s.line([(360, 276), (560, 276)], head=False)
    s.line([(560, 276), (760, 276)], head=False)
    s.text(250, 296, "同期呼び出し", "ts", "start")
    s.text(840, 120, "非同期イベント", "ts")
    return s


if __name__ == "__main__":
    overview().save("overview.svg", "クラウドネイティブの全体像")
    decision().save("decision-flow.svg", "アーキテクチャ選定フロー")
    microservices().save("microservices.svg", "マイクロサービス構成")
    print("generated:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
