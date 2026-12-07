#!/usr/bin/env python3
"""Build a deterministic, source-locked Continuity Card.

The script never invents or re-stages scene geometry. It only neutralizes source imagery,
places exact source-derived detail crops, and adds labels/notes around them.

Spec JSON example:
{
  "title": "CONTINUITY CARD — CURRENT STATE",
  "main": {"path": "/path/frame.jpg", "label": "MAIN STATE BOARD"},
  "details": [
    {"path": "/path/frame.jpg", "crop": [100,80,260,220], "label": "LEFT-EYE INJURY", "mode": "source"}
  ],
  "notes": ["Father seated on sofa edge", "Next opening camera is unbound"]
}
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageDraw, ImageFont


def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSansCondensed-Bold.ttf" if bold else "/usr/share/fonts/dejavu/DejaVuSansCondensed.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def neutral_trace(im: Image.Image) -> Image.Image:
    """Neutralize appearance while retaining exact source pixel geometry."""
    rgb = im.convert("RGB")
    gray = ImageOps.grayscale(rgb)
    gray = ImageOps.autocontrast(gray, cutoff=1)
    smooth = gray.filter(ImageFilter.GaussianBlur(radius=1.15))
    # Quantize tone to suppress surface/identity detail without moving a pixel.
    quant = smooth.quantize(colors=6, method=Image.Quantize.MEDIANCUT).convert("L")
    quant = ImageEnhance.Contrast(quant).enhance(0.82)
    edges = gray.filter(ImageFilter.FIND_EDGES)
    edges = ImageOps.autocontrast(edges)
    edges = ImageEnhance.Contrast(edges).enhance(0.7)
    base = Image.merge("RGB", (quant, quant, quant))
    edge_rgb = Image.merge("RGB", (edges, edges, edges))
    inv_edges = ImageOps.invert(edge_rgb)
    out = Image.blend(base, inv_edges, 0.24)
    return ImageOps.autocontrast(out, cutoff=0.5)


def fit_letterbox(im: Image.Image, box: tuple[int, int], bg=(238,238,238)) -> Image.Image:
    w,h = box
    out = Image.new("RGB", (w,h), bg)
    tmp = im.copy()
    tmp.thumbnail((w,h), Image.Resampling.LANCZOS)
    x=(w-tmp.width)//2; y=(h-tmp.height)//2
    out.paste(tmp,(x,y))
    return out


def wrap(draw, text, fnt, width_px):
    words=text.split()
    lines=[]; cur=""
    for word in words:
        test=(cur+" "+word).strip()
        if draw.textbbox((0,0),test,font=fnt)[2] <= width_px or not cur:
            cur=test
        else:
            lines.append(cur); cur=word
    if cur: lines.append(cur)
    return lines


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--height", type=int, default=1000)
    args=ap.parse_args()

    spec=json.loads(Path(args.spec).read_text())
    W,H=args.width,args.height
    canvas=Image.new("RGB",(W,H),(247,247,247))
    d=ImageDraw.Draw(canvas)
    f_title=font(34,True); f_h=font(22,True); f_body=font(18,False); f_small=font(15,False)
    title=spec.get("title","CONTINUITY CARD — CURRENT STATE")
    d.text((30,22),title,fill=(18,18,18),font=f_title)
    d.text((30,68),"SOURCE-LOCKED GEOMETRY — STATE ONLY, NOT START FRAME",fill=(90,20,20),font=f_h)

    top=110; margin=28; gap=24
    details=spec.get("details",[])
    right_w=500 if details else 0
    main_w=W-2*margin-(right_w+gap if details else 0)
    main_h=H-top-150

    main_spec=spec["main"]
    main_im=Image.open(main_spec["path"]).convert("RGB")
    main_proc=neutral_trace(main_im)
    main_box=fit_letterbox(main_proc,(main_w,main_h))
    canvas.paste(main_box,(margin,top))
    d.rectangle((margin,top,margin+main_w,top+main_h),outline=(25,25,25),width=2)
    d.rectangle((margin,top,margin+main_w,top+42),fill=(25,25,25))
    d.text((margin+14,top+9),main_spec.get("label","MAIN STATE BOARD — SOURCE LOCKED"),fill="white",font=f_h)

    if details:
        x0=margin+main_w+gap
        y=top
        detail_total_h=main_h
        slot_h=max(150,(detail_total_h-10*(len(details)-1))//len(details))
        for det in details:
            src=Image.open(det["path"]).convert("RGB")
            crop=det.get("crop")
            if crop:
                src=src.crop(tuple(map(int,crop)))
            mode=det.get("mode","source")
            if mode=="trace": src=neutral_trace(src)
            box=fit_letterbox(src,(right_w,slot_h-50),(242,242,242))
            d.rectangle((x0,y,x0+right_w,y+slot_h),outline=(110,0,0),width=2)
            d.rectangle((x0,y,x0+right_w,y+44),fill=(135,0,0))
            d.text((x0+12,y+9),det.get("label","CURRENT-STATE DETAIL"),fill="white",font=f_h)
            canvas.paste(box,(x0,y+44))
            y += slot_h+10

    notes=spec.get("notes",[])
    footer_y=top+main_h+18
    d.text((margin,footer_y),"STATE NOTES",fill=(18,18,18),font=f_h)
    x=margin; y=footer_y+34
    for note in notes:
        lines=wrap(d,"• "+note,f_body,W-2*margin)
        for line in lines:
            d.text((x,y),line,fill=(35,35,35),font=f_body); y+=24
        y+=2

    d.text((W-475,H-28),"Geometry from source evidence; appearance neutralized only.",fill=(80,80,80),font=f_small)
    Path(args.output).parent.mkdir(parents=True,exist_ok=True)
    canvas.save(args.output,quality=95)
    print(args.output)

if __name__=="__main__":
    main()
