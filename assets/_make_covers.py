"""Generate cover images for algorithm-design notes."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
AD = ROOT / "algorithm-design"

W, H = 960, 540
BG = (246, 244, 239, 255)
INK = (28, 25, 23, 255)
MUTED = (120, 113, 108, 255)
ACCENT = (15, 118, 110, 255)
ACCENT_SOFT = (153, 246, 228, 255)
LINE = (214, 211, 209, 255)
BLUE = (29, 78, 216, 255)
PINK = (190, 24, 93, 255)
AMBER = (180, 83, 9, 255)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        Path(r"C:\Windows\Fonts\msyhbd.ttc") if bold else Path(r"C:\Windows\Fonts\msyh.ttc"),
        Path(r"C:\Windows\Fonts\segoeuib.ttf") if bold else Path(r"C:\Windows\Fonts\segoeui.ttf"),
        Path(r"C:\Windows\Fonts\arialbd.ttf") if bold else Path(r"C:\Windows\Fonts\arial.ttf"),
    ]
    for p in candidates:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGBA", (W, H), BG)
    draw = ImageDraw.Draw(img)
    # soft corner frame
    draw.rounded_rectangle((28, 28, W - 29, H - 29), radius=28, outline=LINE, width=2)
    # accent bar
    draw.rounded_rectangle((28, 28, 42, H - 29), radius=8, fill=ACCENT)
    return img, draw


def title_block(draw: ImageDraw.ImageDraw, eyebrow: str, title: str) -> None:
    draw.text((72, 52), eyebrow, font=font(22), fill=MUTED)
    draw.text((72, 88), title, font=font(40, bold=True), fill=INK)


def save(img: Image.Image, slug: str) -> None:
    out = AD / slug / "cover.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    # flatten to RGB for smaller png
    rgb = Image.new("RGB", img.size, BG[:3])
    rgb.paste(img, mask=img.split()[-1])
    rgb.save(out, optimize=True)
    print("wrote", out.relative_to(ROOT))


def cover_stable_matching() -> None:
    img, draw = canvas()
    title_block(draw, "Algorithm Design · Ch 1.1", "稳定匹配")

    left = ["A", "B", "C"]
    right = ["X", "Y", "Z"]
    lx, rx = 220, 720
    ys = [220, 320, 420]
    matches = [(0, 0), (1, 1), (2, 2)]
    extras = [(0, 1), (1, 0), (2, 0)]

    for i, j in extras:
        draw.line((lx, ys[i], rx, ys[j]), fill=LINE, width=2)
    for i, j in matches:
        draw.line((lx, ys[i], rx, ys[j]), fill=ACCENT, width=5)

    for i, name in enumerate(left):
        draw.ellipse((lx - 28, ys[i] - 28, lx + 28, ys[i] + 28), fill=(219, 234, 254), outline=BLUE, width=3)
        draw.text((lx, ys[i]), name, font=font(24, bold=True), fill=BLUE, anchor="mm")
    for i, name in enumerate(right):
        draw.ellipse((rx - 28, ys[i] - 28, rx + 28, ys[i] + 28), fill=(252, 231, 243), outline=PINK, width=3)
        draw.text((rx, ys[i]), name, font=font(24, bold=True), fill=PINK, anchor="mm")

    draw.text((lx, 175), "医院", font=font(18), fill=BLUE, anchor="mm")
    draw.text((rx, 175), "学生", font=font(18), fill=PINK, anchor="mm")
    save(img, "ch1-stable-matching")


def cover_five_problems() -> None:
    img, draw = canvas()
    title_block(draw, "Algorithm Design · Ch 1.2", "五类代表性问题")

    labels = ["区间调度", "带权区间", "二分匹配", "独立集", "竞争选址"]
    colors = [
        (220, 252, 231),
        (187, 247, 208),
        (153, 246, 228),
        (254, 243, 199),
        (254, 226, 226),
    ]
    edges = [ACCENT, ACCENT, (15, 118, 110), AMBER, (185, 28, 28)]
    x0, y0 = 90, 200
    box_w, box_h = 140, 72
    gap = 24
    for i, (lab, fill, edge) in enumerate(zip(labels, colors, edges)):
        x = x0 + i * (box_w + gap)
        y = y0 + i * 18
        draw.rounded_rectangle((x, y, x + box_w, y + box_h), radius=14, fill=fill, outline=edge, width=2)
        draw.text((x + box_w / 2, y + box_h / 2), lab, font=font(20, bold=True), fill=INK, anchor="mm")
        if i < len(labels) - 1:
            nx = x + box_w + 4
            ny = y + box_h / 2 + 8
            draw.line((x + box_w - 4, y + box_h / 2, nx + 8, ny), fill=MUTED, width=2)
    draw.text((72, 470), "贪心 → 动态规划 → 网络流 → NP → PSPACE", font=font(20), fill=MUTED)
    save(img, "ch1-five-problems")


def cover_tv() -> None:
    img, draw = canvas()
    title_block(draw, "第1章习题3", "两家电视网的稳定节目表")

    # two TV frames with slot grids
    def tv(x: int, label: str, fills: list[tuple[int, int, int]]) -> None:
        draw.rounded_rectangle((x, 180, x + 340, 430), radius=18, fill=(255, 255, 255), outline=LINE, width=2)
        draw.text((x + 170, 205), label, font=font(22, bold=True), fill=INK, anchor="mm")
        slots = [(0, "晚间1"), (1, "晚间2"), (2, "晚间3")]
        for i, name in slots:
            y = 245 + i * 55
            draw.rounded_rectangle((x + 28, y, x + 312, y + 42), radius=10, fill=fills[i], outline=ACCENT, width=1)
            draw.text((x + 170, y + 21), name, font=font(18), fill=INK, anchor="mm")

    tv(80, "电视网 A", [(204, 251, 241), (153, 246, 228), (94, 234, 212)])
    tv(540, "电视网 B", [(254, 243, 199), (253, 230, 138), (252, 211, 77)])
    # vs mark
    draw.ellipse((445, 285, 515, 355), fill=ACCENT)
    draw.text((480, 320), "vs", font=font(24, bold=True), fill=BG[:3], anchor="mm")
    save(img, "ch1-ex3-tv-networks")


def cover_residents() -> None:
    img, draw = canvas()
    title_block(draw, "第1章习题4", "医院与医学生的稳定分配")

    # hospitals as capacity boxes
    hospitals = [("H1", 2), ("H2", 2), ("H3", 1)]
    students = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]
    hx = [160, 400, 640]
    hy = 250
    for (name, cap), x in zip(hospitals, hx):
        draw.rounded_rectangle((x - 70, hy - 50, x + 70, hy + 70), radius=16, fill=(204, 251, 241), outline=ACCENT, width=2)
        draw.text((x, hy - 18), name, font=font(24, bold=True), fill=ACCENT, anchor="mm")
        draw.text((x, hy + 22), f"{cap} 个名额", font=font(18), fill=MUTED, anchor="mm")

    # students row; last two greyed as unmatched surplus
    for i, s in enumerate(students):
        x = 90 + i * 110
        y = 420
        matched = i < 5
        fill = (219, 234, 254) if matched else (226, 232, 240)
        edge = BLUE if matched else MUTED
        draw.ellipse((x - 26, y - 26, x + 26, y + 26), fill=fill, outline=edge, width=2)
        draw.text((x, y), s, font=font(16, bold=True), fill=edge, anchor="mm")
        if matched:
            # line up to nearest hospital
            hx_i = hx[min(i // 2, 2)]
            draw.line((x, y - 26, hx_i, hy + 70), fill=LINE, width=2)

    draw.text((72, 480), "学生多于名额：总有人落选，但仍求稳定分配", font=font(18), fill=MUTED)
    save(img, "ch1-ex4-residents")


def cover_indifference() -> None:
    img, draw = canvas()
    title_block(draw, "第1章习题5", "允许并列时的稳定匹配")

    # preference list with a tie
    draw.text((72, 180), "某位同学的偏好", font=font(22), fill=MUTED)
    rows = [
        ("第 1", ["m1"], False),
        ("第 2", ["m2", "m3"], True),
        ("第 3", ["m4"], False),
    ]
    y = 230
    for rank, names, tied in rows:
        draw.text((90, y + 22), rank, font=font(20), fill=MUTED, anchor="lm")
        x = 200
        for j, name in enumerate(names):
            fill = (254, 243, 199) if tied else ACCENT_SOFT
            edge = AMBER if tied else ACCENT
            draw.rounded_rectangle((x, y, x + 120, y + 52), radius=12, fill=fill, outline=edge, width=2)
            draw.text((x + 60, y + 26), name, font=font(22, bold=True), fill=INK, anchor="mm")
            x += 140
        if tied:
            draw.text((x + 10, y + 26), "并列 / 无所谓", font=font(18), fill=AMBER, anchor="lm")
        y += 80

    draw.rounded_rectangle((620, 220, 880, 420), radius=18, fill=(255, 255, 255), outline=LINE, width=2)
    draw.text((750, 265), "强不稳定", font=font(22, bold=True), fill=(185, 28, 28), anchor="mm")
    draw.text((750, 310), "双方都更愿意", font=font(18), fill=MUTED, anchor="mm")
    draw.text((750, 365), "弱不稳定", font=font(22, bold=True), fill=AMBER, anchor="mm")
    draw.text((750, 405), "一方无所谓也可", font=font(18), fill=MUTED, anchor="mm")
    save(img, "ch1-ex5-indifference")


def main() -> None:
    cover_stable_matching()
    cover_five_problems()
    cover_tv()
    cover_residents()
    cover_indifference()


if __name__ == "__main__":
    main()
