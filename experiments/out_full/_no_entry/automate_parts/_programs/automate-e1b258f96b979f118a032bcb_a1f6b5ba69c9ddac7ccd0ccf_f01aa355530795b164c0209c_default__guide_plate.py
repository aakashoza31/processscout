import math

import sand3d as s3d


def guide_plate_alone():
    b0 = guide_plate_body()
    return s3d.assembly("guide_plate_alone", b0)


def guide_plate_body():
    return s3d.group(
        "guide_plate_body",
        s3d.transform(guide_plate("guide_plate"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def guide_plate(name, w=150, d=100, t=20, bore_d=10, groove_w=110, groove_d=80, groove_width=11):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    plate = elliptical_channel(plate, groove_w, groove_d, groove_width, t / 2)
    s3d.hole(plate, bore_d, depth=t / 2, on=plate.face("top"))
    return plate


def elliptical_channel(plate, w, d, width, depth):
    outline = s3d.ellipse(w, d)
    outer = s3d.extrude("channel", outline, depth)
    inner = s3d.extrude("island", s3d.offset(outline, -width), depth)
    channel = s3d.cut(outer, inner)
    return s3d.cut(plate, channel)
