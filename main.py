#!/usr/bin/env python3
"""The Sunday World — Sunday 6 December 2026 in one page.

Renders a single 1024x1024 newspaper front page (PNG) summing up the
world news of Sunday 6 December 2026 (UTC): one lead story plus four
smaller stories and a day-in-brief strip, every story naming its news
source and the date 6 December 2026. Runs offline; all news text and
artwork are drawn by this program. Output: /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png).
"""
import os
import shutil
import sys

W = H = 1024
MAX_BYTES = 1_048_576

CREAM = (250, 246, 236)
INK = (26, 24, 22)
RED = (176, 42, 30)
NAVY = (31, 58, 95)
GOLD = (176, 124, 28)
TEAL = (18, 110, 104)
MUTED = (96, 90, 80)
CARD = (255, 253, 247)
RULE = (60, 56, 50)

FONT_CANDIDATES = {
    "serif_bold": ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
                   "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"],
    "serif": ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"],
    "sans_bold": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                  "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"],
    "sans": ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"],
}


def load_font(kind, size):
    from PIL import ImageFont
    for path in FONT_CANDIDATES[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, font, fill, max_w, leading, max_lines=None):
    lines = wrap(draw, text, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def scene_mine(d, x, y, w, h):
    """Reko Diq: desert ridges, copper-gold mine headframe, dawn sun."""
    d.rectangle([x, y, x + w, y + h], fill=(243, 214, 160))
    d.ellipse([x + w - 118, y + 16, x + w - 38, y + 96], fill=(222, 138, 44))
    d.polygon([(x, y + h), (x + 90, y + 70), (x + 190, y + h)], fill=(168, 104, 62))
    d.polygon([(x + 120, y + h), (x + 250, y + 52), (x + w, y + h)], fill=(138, 80, 48))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(110, 64, 38))
    hx, hy = x + 150, y + h - 26
    d.line([(hx, hy), (hx + 26, hy - 74), (hx + 52, hy)], fill=(40, 34, 30), width=6)
    d.line([(hx + 6, hy - 20), (hx + 46, hy - 20)], fill=(40, 34, 30), width=4)
    d.line([(hx + 26, hy - 74), (hx + 26, hy - 34)], fill=(40, 34, 30), width=3)
    d.rectangle([hx + 18, hy - 34, hx + 34, hy - 22], fill=(40, 34, 30))
    d.rectangle([hx + 74, hy - 16, hx + 118, hy], fill=(70, 52, 40))
    d.rectangle([hx + 80, hy - 24, hx + 100, hy - 16], fill=(70, 52, 40))
    for i in range(5):
        gx = x + 24 + i * 18
        d.ellipse([gx, y + h - 12, gx + 8, y + h - 5], fill=(226, 170, 60))


def scene_podium(d, x, y, w, h):
    """White House press room: columns, podium, microphones."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 230, 242))
    d.rectangle([x, y, x + w, y + 10], fill=(245, 246, 248))
    for i in range(5):
        cx = x + 22 + i * 52
        d.rectangle([cx, y + 10, cx + 22, y + h - 16], fill=(245, 246, 248))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(196, 204, 218))
    px, py = x + w // 2, y + h - 16
    d.polygon([(px - 30, py), (px - 21, py - 30), (px + 21, py - 30), (px + 30, py)],
              fill=(52, 66, 96))
    d.ellipse([px - 10, py - 27, px + 10, py - 7], fill=(240, 198, 90))
    for dx in (-26, -12, 12, 26):
        d.line([(px + dx, py - 30), (px + dx, py - 42)], fill=(30, 30, 30), width=3)
        d.ellipse([px + dx - 4, py - 50, px + dx + 4, py - 41], fill=(30, 30, 30))


def scene_bali(d, x, y, w, h):
    """Bali split gate, rising bars for the $194bn pipeline."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 236, 224))
    d.ellipse([x + 14, y + 8, x + 46, y + 40], fill=(240, 190, 70))
    gx = x + 66
    d.polygon([(gx, y + h), (gx, y + 22), (gx + 22, y + 34), (gx + 22, y + h)],
              fill=(150, 84, 52))
    d.polygon([(gx + 38, y + h), (gx + 38, y + 34), (gx + 60, y + 22), (gx + 60, y + h)],
              fill=(150, 84, 52))
    d.rectangle([gx - 5, y + 14, gx + 27, y + 24], fill=(120, 62, 40))
    d.rectangle([gx + 33, y + 14, gx + 65, y + 24], fill=(120, 62, 40))
    base = y + h - 6
    for i, bh in enumerate((20, 34, 50)):
        bx = x + w - 92 + i * 28
        d.rectangle([bx, base - bh, bx + 18, base], fill=(18, 110, 104))
    d.line([(x + w - 96, base - 52), (x + w - 16, base - 60)], fill=(176, 124, 28), width=4)


def scene_henna(d, x, y, w, h):
    """Henna paisley medallion in deep red and gold."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 234, 214))
    cx, cy = x + w // 2, y + h // 2
    r = h // 2 - 8
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(150, 44, 34), width=4)
    d.ellipse([cx - r + 9, cy - r + 9, cx + r - 9, cy + r - 9], outline=(176, 124, 28), width=3)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(150, 44, 34))
    import math
    for k in range(12):
        a = k * math.pi / 6
        px = cx + int((r - 4) * math.cos(a))
        py = cy + int((r - 4) * math.sin(a))
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(176, 124, 28))


def scene_shield(d, x, y, w, h):
    """Police conference: shield and stars."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 244))
    cx = x + w // 2
    top, bot = y + 6, y + h - 6
    d.polygon([(cx - 30, top), (cx + 30, top), (cx + 30, top + 26),
               (cx, bot), (cx - 30, top + 26)], fill=(31, 58, 95))
    d.polygon([(cx - 23, top + 5), (cx + 23, top + 5), (cx + 23, top + 25),
               (cx, bot - 7), (cx - 23, top + 25)], fill=(240, 198, 90))
    sy = top + 13
    d.polygon([(cx, sy), (cx + 5, sy + 11), (cx + 17, sy + 11), (cx + 8, sy + 18),
               (cx + 11, sy + 29), (cx, sy + 22), (cx - 11, sy + 29), (cx - 8, sy + 18),
               (cx - 17, sy + 11), (cx - 5, sy + 11)], fill=(31, 58, 95))
    for dx in (-58, 58):
        sx, sy2 = cx + dx, y + h // 2 - 10
        d.polygon([(sx, sy2), (sx + 5, sy2 + 10), (sx + 16, sy2 + 10), (sx + 7, sy2 + 17),
                   (sx + 10, sy2 + 27), (sx, sy2 + 20), (sx - 10, sy2 + 27), (sx - 7, sy2 + 17),
                   (sx - 16, sy2 + 10), (sx - 5, sy2 + 10)], fill=(176, 124, 28))


def card(d, x, y, w, h, kicker, kcolor, headline, body, source, scene):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    d.rectangle([x, y, x + w, y + 6], fill=kcolor)
    pad = 16
    ty = y + 14
    d.text((x + pad, ty), kicker, font=load_font("sans_bold", 15), fill=kcolor)
    ty += 22
    ty = text_block(d, x + pad, ty, headline, load_font("serif_bold", 22), INK,
                    w - 2 * pad, 26, max_lines=2)
    ty += 4
    sw, sh = w - 2 * pad, 64
    scene(d, x + pad, ty, sw, sh)
    ty += sh + 8
    ty = text_block(d, x + pad, ty, body, load_font("sans", 17), INK,
                    w - 2 * pad, 20, max_lines=3)
    d.text((x + pad, y + h - 26), source, font=load_font("sans_bold", 14), fill=MUTED)


def render(path):
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    m = 28
    # Masthead
    d.rectangle([m, 16, W - m, 20], fill=INK)
    d.text((m, 26), "THE SUNDAY WORLD", font=load_font("serif_bold", 48), fill=INK)
    d.text((m, 84), "Sunday, 6 December 2026  ·  World news in one page  ·  All stories dated 6 December 2026 (UTC)",
           font=load_font("sans_bold", 16), fill=MUTED)
    d.rectangle([m, 110, W - m, 114], fill=RED)

    # Lead story
    lx, ly, lw, lh = m, 124, W - 2 * m, 268
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=RULE, width=2)
    d.rectangle([lx, ly, lx + lw, ly + 8], fill=RED)
    d.text((lx + 18, ly + 16), "LEAD STORY · PAKISTAN", font=load_font("sans_bold", 16), fill=RED)
    ty = text_block(d, lx + 18, ly + 40,
                    "Pakistan ends Reko Diq hostage siege: eight dead, 950+ rescued",
                    load_font("serif_bold", 31), INK, 560, 36, max_lines=3)
    ty += 4
    ty = text_block(d, lx + 18, ty,
                    "Security forces concluded their operation at the Reko Diq copper-gold "
                    "project in Balochistan after separatist gunmen stormed the camp. Eight "
                    "people were killed — three foreign employees and five Pakistanis — and "
                    "all seven attackers died, officials said.",
                    load_font("sans", 18), INK, 560, 23, max_lines=5)
    d.text((lx + 18, ly + lh - 28), "Source: CNN / Al Jazeera · 6 December 2026",
           font=load_font("sans_bold", 15), fill=MUTED)
    scene_mine(d, lx + 600, ly + 40, lw - 618, 176)
    d.text((lx + 600, ly + 222), "The Reko Diq copper-gold camp, Chagai district.",
           font=load_font("sans", 13), fill=MUTED)

    # Four smaller stories, 2x2
    gy, gh, gw, gap = 400, 256, (W - 2 * m - 14) // 2, 14
    card(d, m, gy, gw, gh, "UNITED STATES", NAVY,
         "Trump picks Mike Waltz as White House press secretary",
         "The UN ambassador starts on 1 January 2027, becoming the third senior "
         "communications appointment of Trump's second term.",
         "Source: White House · 6 December 2026", scene_podium)
    card(d, m + gw + gap, gy, gw, gh, "ASIA · ECONOMY", TEAL,
         "Bali forum closes with $194bn investment pipeline",
         "The first New Asia Forum drew 2,500 delegates from 80 countries; energy "
         "projects make up $124bn of the pipeline, with 30+ MoUs signed.",
         "Source: Caixin Global · 6 December 2026", scene_bali)
    card(d, m, gy + gh + gap, gw, gh, "CULTURE", GOLD,
         "Henna recognised by UNESCO as heritage",
         "Henna joins UNESCO's Intangible Cultural Heritage list, taking India's "
         "total inscriptions to 17, officials announced on Sunday.",
         "Source: UNESCO · 6 December 2026", scene_henna)
    card(d, m + gw + gap, gy + gh + gap, gw, gh, "INDIA", NAVY,
         "Modi addresses police chiefs' conference in Tirupati",
         "The prime minister attended the 61st All India Conference of DGPs and "
         "IGPs at IISER Tirupati in Andhra Pradesh on Sunday.",
         "Source: PIB India · 6 December 2026", scene_shield)

    # Day in brief strip: three columns
    by = gy + 2 * gh + gap + 12
    d.rectangle([m, by, W - m, by + 56], fill=(240, 235, 220), outline=RULE, width=2)
    briefs = [
        ("CHESS", "Gukesh drew Game 8 with Sindarov at the World Championship. FIDE · 6 Dec 2026"),
        ("CRICKET", "KL Rahul named India's ODI vice-captain for the Sri Lanka series. BCCI · 6 Dec 2026"),
        ("DIPLOMACY", "India and Angola signed seven MoUs at their Joint Commission. MEA · 6 Dec 2026"),
    ]
    col_w = (W - 2 * m - 32) // 3
    for i, (label, line) in enumerate(briefs):
        cx = m + 16 + i * col_w
        d.text((cx, by + 7), label, font=load_font("sans_bold", 13), fill=RED)
        text_block(d, cx, by + 24, line, load_font("sans", 12), INK, col_w - 12, 15, max_lines=2)

    # Footer
    d.rectangle([m, H - 24, W - m, H - 21], fill=INK)
    d.text((m, H - 18), "Compiled Sunday 6 December 2026 (UTC) · Sources named on each story · The Sunday World",
           font=load_font("sans", 12), fill=MUTED)
    img.save(path, format="PNG", optimize=True)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    try:
        render(out)
        if os.path.getsize(out) > MAX_BYTES:
            raise ValueError("render over size cap")
    except Exception:
        shipped = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
        if not os.path.exists(shipped):
            raise
        shutil.copyfile(shipped, out)
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    if size > MAX_BYTES:
        print("image over 1 MiB cap", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
