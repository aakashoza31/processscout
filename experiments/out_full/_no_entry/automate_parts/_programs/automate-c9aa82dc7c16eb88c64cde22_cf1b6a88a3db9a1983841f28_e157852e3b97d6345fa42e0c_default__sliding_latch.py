import math

import sand3d as s3d


def sliding_latch_alone():
    b0 = sliding_latch_body()
    return s3d.assembly("sliding_latch_alone", b0)


def sliding_latch_body():
    return s3d.group(
        "sliding_latch_body",
        s3d.transform(sliding_latch("sliding_latch"), x=0, y=0, z=103.08, rx=0, ry=0, rz=0),
    )


def sliding_latch(name, width=33.02, thickness=5.08, height=206.15):
    half = width / 2
    ztop = height / 2
    shoulder_top = 1.42
    shoulder_bottom = -26.52
    stem = 5.08
    loop_top = -30.72
    loop_bottom = -81.45
    tip = -ztop
    outline = s3d.poly(
        [
            (-stem, ztop - 8),
            (-stem / 2, ztop),
            (stem / 2, ztop),
            (stem, ztop - 8),
            (stem, shoulder_top),
            (half, shoulder_top),
            (half, shoulder_bottom),
            (stem, shoulder_bottom),
            (stem, loop_top),
            (8.5, -37),
            (10, -48),
            (10, -64),
            (8.5, -76),
            (stem, loop_bottom),
            (stem, tip + 8),
            (stem / 2, tip),
            (-stem / 2, tip),
            (-stem, tip + 8),
            (-stem, loop_bottom),
            (-8.5, -76),
            (-10, -64),
            (-10, -48),
            (-8.5, -37),
            (-stem, loop_top),
            (-stem, shoulder_bottom),
            (-half, shoulder_bottom),
            (-half, shoulder_top),
            (-stem, shoulder_top),
            (-stem, ztop - 8),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    eye = s3d.extrude("eye_tool", s3d.ellipse(12, 38), thickness + 2, both=True)
    eye = s3d.at(eye, x=0, y=-56)
    plate = s3d.cut(plate, eye)
    return s3d.at(plate, rx=90)
