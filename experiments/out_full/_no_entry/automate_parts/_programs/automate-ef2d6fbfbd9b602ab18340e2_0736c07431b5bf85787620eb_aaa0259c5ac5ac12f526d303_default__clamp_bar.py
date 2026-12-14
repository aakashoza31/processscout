import math

import sand3d as s3d


def clamp_bar_alone():
    b0 = clamp_bar_body()
    return s3d.assembly("clamp_bar_alone", b0)


def clamp_bar_body():
    return s3d.group(
        "clamp_bar_body",
        s3d.transform(clamp_bar("clamp_bar"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def clamp_bar(name, w=70, d=14, h=25, bore_d=9, bore_pitch=42):
    bar = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(bar, bore_d, depth=d, on=s3d.grid(2, 1, bore_pitch, 0).turn(rx=90))
    relief = s3d.at(s3d.extrude("relief", s3d.rect(14, 4), h, both=True), y=-d / 2 + 2)
    s3d.cut(bar, relief)
    return bar
