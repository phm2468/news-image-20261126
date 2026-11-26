#!/usr/bin/env python3
"""Compose the 1024x1024 front-page news image for 26 November 2026.

Same layout as the 25 November page: masthead, one main photo with
headline, three panels with headlines, and a bottom ticker strip.
All text is drawn here so every headline is crisp and spelled exactly
as written.
"""
from PIL import Image, ImageDraw, ImageFont

W = 1024
BG = (16, 18, 22)
WHITE = (245, 245, 240)
GREY = (170, 175, 182)
RED = (200, 40, 40)
GOLD = (232, 197, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

ASSETS = "assets"


def font(path, size):
    return ImageFont.truetype(path, size)


def cover(img, box_w, box_h):
    scale = max(box_w / img.width, box_h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)))
    x = (img.width - box_w) // 2
    y = (img.height - box_h) // 2
    return img.crop((x, y, x + box_w, y + box_h))


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def main():
    canvas = Image.new("RGB", (W, W), BG)
    d = ImageDraw.Draw(canvas)

    d.text((W // 2, 26), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 54),
           fill=WHITE, anchor="ma")
    d.text((W // 2, 100), "THURSDAY · 26 NOVEMBER 2026", font=font(SANS_B, 26),
           fill=GOLD, anchor="ma")
    d.line([(32, 142), (W - 32, 142)], fill=RED, width=4)

    main_img = Image.open(f"{ASSETS}/media-generation-news26-tariffs-0-cd3f7f04-d7ed-4f2f-b4d8-891c784df054.webp").convert("RGB")
    canvas.paste(cover(main_img, W - 64, 400), (32, 158))
    d.rectangle([(32, 470), (W - 32, 558)], fill=(0, 0, 0))
    d.text((48, 482), "TARIFFS, ROUND TWO", font=font(SANS_B, 44), fill=WHITE)
    d.text((48, 532), "Washington moves on 14 countries; China duties near 45% under Section 301",
           font=font(SANS, 21), fill=GREY)

    panels = [
        ("media-generation-news26-storm-0-1f9589ac-5128-44e7-82f9-e69ac4ed4ca8.webp",
         "STORM STALLS THANKSGIVING",
         "Macy's parade delayed two days by storm, a first; giant waves batter the California coast"),
        ("media-generation-news26-airbase-0-d1bb2c7a-d6db-4f2e-91e6-716eecc9f049.webp",
         "UKRAINE HITS RUSSIAN AIR BASE",
         "Kyiv says five jets damaged; dozens of nations demand Russia stop using tear gas"),
        ("media-generation-news26-kim-0-a88345ce-7973-40fe-b66b-dcadcbb225e6.webp",
         "KIM: MORE TACTICAL NUKES",
         "Kim Jong Un orders a wider deployment of tactical nuclear weapons"),
    ]
    pw = (W - 64 - 2 * 16) // 3
    x = 32
    for fname, head, sub in panels:
        img = Image.open(f"{ASSETS}/{fname}").convert("RGB")
        canvas.paste(cover(img, pw, 190), (x, 574))
        y = 774
        for line in wrap(d, head, font(SANS_B, 24), pw):
            d.text((x, y), line, font=font(SANS_B, 24), fill=WHITE)
            y += 29
        y += 4
        for line in wrap(d, sub, font(SANS, 17), pw):
            d.text((x, y), line, font=font(SANS, 17), fill=GREY)
            y += 21
        x += pw + 16

    d.line([(32, 952), (W - 32, 952)], fill=RED, width=3)
    d.text((W // 2, 966), "BIRTHRIGHT ORDER BLOCKED AGAIN  ·  30 DEAD IN CAIRO TANKER BLAZE",
           font=font(SANS_B, 21), fill=GOLD, anchor="ma")

    canvas.save("entry.png")
    print("saved entry.png", canvas.size)


if __name__ == "__main__":
    main()
