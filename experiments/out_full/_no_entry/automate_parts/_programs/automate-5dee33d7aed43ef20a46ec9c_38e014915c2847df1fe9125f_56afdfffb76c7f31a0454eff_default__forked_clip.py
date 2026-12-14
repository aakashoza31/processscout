import math

import sand3d as s3d


def forked_clip_alone():
    b0 = forked_clip_body()
    return s3d.assembly("forked_clip_alone", b0)


def forked_clip_body():
    return s3d.group(
        "forked_clip_body",
        s3d.transform(forked_clip("forked_clip"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def forked_clip(name, w=10, d=3, h=8, bore_d=6, slot_w=1):
    shoulder = w / 2 - h / 2
    inner = bore_d / 2 - slot_w
    profile = s3d.poly(
        [
            (-w / 2, h / 2),
            (-w / 2, shoulder),
            s3d.arc(center=(0, shoulder), r=w / 2, start=180, end=360),
            (w / 2, h / 2),
            (bore_d / 2, h / 2),
            (bore_d / 2, shoulder),
            (inner, shoulder),
            (inner, h / 2),
            (-inner, h / 2),
            (-inner, shoulder),
            (-bore_d / 2, shoulder),
            (-bore_d / 2, h / 2),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    saddle_z = h / 2 + math.sqrt((bore_d / 2) ** 2 - inner**2)
    return saddle(part, bore_d, d, saddle_z)


def saddle(part, diameter, depth, height):
    return s3d.hole(
        part, diameter, on=s3d.Frame((0, -depth / 2, height), normal=(0, -1, 0)), depth=depth
    )
