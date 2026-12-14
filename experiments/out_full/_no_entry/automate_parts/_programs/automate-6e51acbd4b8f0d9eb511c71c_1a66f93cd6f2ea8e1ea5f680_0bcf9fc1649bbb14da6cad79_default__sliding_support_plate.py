import math

import sand3d as s3d


def sliding_support_plate_alone():
    b0 = sliding_support_plate_body()
    return s3d.assembly("sliding_support_plate_alone", b0)


def sliding_support_plate_body():
    return s3d.group(
        "sliding_support_plate_body",
        s3d.transform(
            sliding_support_plate("sliding_support_plate"), x=0, y=0, z=2.05, rx=0, ry=0, rz=0
        ),
    )


def sliding_support_plate(
    name,
    w=122.07,
    d=114,
    t=4.1,
    pad_d=20.6,
    reach=66.28,
    spine_w=40,
    arm_w=12,
    floor=1,
    rim=1,
    window=29,
    pitch=36.5,
    tab=6,
    drill=2.2,
):
    plate = outline(name, spine_w, d, arm_w, pad_d, reach, t)
    inset = outline(
        "recess", spine_w - 2 * rim, d - 2 * rim, arm_w - 2 * rim, pad_d - 2 * rim, reach, t
    )
    s3d.cut(plate, s3d.at(inset, z=floor))
    ear = s3d.at(s3d.extrude("ear", s3d.slot(9, tab), floor), x=spine_w / 2)
    s3d.join(plate, ear, s3d.transform(s3d.copy(ear), mirror="x"))
    cut_windows(plate, window, pitch, tab, t, drill)
    s3d.hole(plate, drill, on=s3d.grid(2, 1, spine_w + tab))
    pad_holes(plate, reach, 5.2, drill, tab)
    s3d.hole(plate, drill + 1, on=s3d.grid(2, 2, window + 1, window + 1))
    s3d.hole(plate, drill + 0.5, on=s3d.grid(2, 2, window - 1, d - 10))
    return s3d.at(plate, z=-t / 2)


def outline(name, width, length, arm_width, pad_d, reach, height):
    ob = s3d.extrude(name, s3d.rect(width, length, r=5), height)
    arm = s3d.at(s3d.extrude("arm", s3d.rect(reach, arm_width, r=2), height), x=reach / 2)
    s3d.join(ob, s3d.at(arm, on=s3d.ring(2, 0, start=40, angle=180)))
    pad = s3d.at(s3d.cylinder("pad", pad_d, height), x=reach)
    s3d.join(ob, s3d.at(pad, on=s3d.ring(2, 0, start=40, angle=180)))
    s3d.join(ob, s3d.transform(s3d.copy(ob), mirror="x"))
    return ob


def cut_windows(ob, size, pitch, tab, height, drill):
    a = size / 2
    b = a - tab
    profile = s3d.poly(
        [
            (-b, -a),
            (b, -a),
            (b, -b),
            (a, -b),
            (a, b),
            (b, b),
            (b, a),
            (-b, a),
            (-b, b),
            (-a, b),
            (-a, -b),
            (-b, -b),
        ]
    )
    s3d.pocket(
        ob, profile, on=s3d.grid(1, 3, 0, pitch, on=s3d.Frame((0, 0, height))), depth=height * 2
    )
    for frame in s3d.grid(1, 3, 0, pitch):
        s3d.hole(ob, drill, on=s3d.grid(2, 2, size - tab, size - tab, on=frame))
    return ob


def pad_holes(ob, reach, bore, drill, pitch):
    for angle in (40, 140):
        for frame in s3d.ring(2, reach, start=angle, angle=180):
            s3d.hole(ob, bore, on=frame)
            s3d.hole(ob, drill, on=s3d.ring(4, pitch, on=frame))
    return ob
