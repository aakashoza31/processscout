import math

import sand3d as s3d


def dial_retaining_clip_alone():
    b0 = dial_retaining_clip_body()
    return s3d.assembly("dial_retaining_clip_alone", b0)


def dial_retaining_clip_body():
    return s3d.group(
        "dial_retaining_clip_body",
        s3d.transform(
            dial_retaining_clip("dial_retaining_clip"), x=0, y=0, z=0.9, rx=0, ry=0, rz=0
        ),
    )


def dial_retaining_clip(name, d=9.4, bore=5, t=1.8, gap=0.08):
    clip = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(clip, bore, depth=t)
    bridge = s3d.at(s3d.extrude("bore_chord", s3d.rect(3.0, 0.8), t, both=True), y=2.35)
    s3d.join(clip, bridge)
    split = s3d.at(s3d.extrude("split", s3d.rect(gap, d / 2), t + 2, both=True), y=-d / 4)
    s3d.cut(clip, split)
    return clip
