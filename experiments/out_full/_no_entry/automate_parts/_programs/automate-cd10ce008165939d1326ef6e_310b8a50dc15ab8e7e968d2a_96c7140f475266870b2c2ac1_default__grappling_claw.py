import math

import sand3d as s3d


def grappling_claw_alone():
    b0 = grappling_claw_body()
    return s3d.assembly("grappling_claw_alone", b0)


def grappling_claw_body():
    return s3d.group(
        "grappling_claw_body",
        s3d.transform(grappling_claw("grappling_claw"), x=0, y=0, z=12.78, rx=0, ry=0, rz=0),
    )


def grappling_claw(
    name,
    width=25.55,
    length=69,
    shaft_d=5,
    shaft_l=18,
    finger_r=14.1,
    stem_d=3.54,
    stem_r=12.33,
    tip_d=6.61,
    tip_r=13.88,
    tip_l=5,
    web_start=-14.5,
    shoulder=19.5,
    neck_r=16.23,
    neck_d=11.33,
    flat=1.2,
):
    handle = s3d.at(s3d.cylinder(name, shaft_d, shaft_l), z=web_start - shaft_l)
    cap = s3d.at(s3d.sphere("cap", shaft_d), z=-length / 2)
    s3d.join(handle, cap)
    finger = tapered_finger(finger_r, web_start, shoulder, shaft_d)
    fingers = s3d.at(finger, on=s3d.ring(4, 0), z=shoulder)
    s3d.join(handle, fingers)
    neck = s3d.cylinder("neck", neck_d, tip_l)
    necks = s3d.at(neck, on=s3d.ring(4, neck_r, start=45), z=shoulder)
    stem = s3d.cylinder("stem", stem_d, 2 * tip_l)
    stems = s3d.at(stem, on=s3d.ring(4, stem_r, start=45), z=shoulder)
    tip = s3d.cylinder("tip", tip_d, tip_l)
    tips = s3d.at(tip, on=s3d.ring(4, tip_r, start=45), z=length / 2 - tip_l)
    s3d.join(handle, necks, stems, tips)
    envelope = s3d.at(s3d.cylinder("envelope", 2 * finger_r, length), z=-length / 2)
    s3d.intersect(handle, envelope)
    trim = s3d.at(
        s3d.box("flat", shaft_d, shaft_d, tip_l),
        y=(shaft_d + flat) / 2,
        z=web_start - shaft_l + tip_l,
    )
    other = s3d.transform(s3d.copy(trim), mirror="y")
    s3d.cut(handle, trim, other)
    return s3d.transform(handle, rx=-90)


def tapered_finger(radius, start, shoulder, shaft_d):
    a = 30
    inner = shaft_d
    profile = s3d.poly(
        [
            (inner / math.sqrt(2), inner / math.sqrt(2)),
            (radius * math.cos(math.radians(a)), radius / 2),
            s3d.arc(r=radius, start=a, end=90 - a),
        ]
    )
    h = shoulder - start
    return s3d.sweep("finger", profile, [(0, 0, 0), (0, 0, -h)], scale=shaft_d / (2 * radius))
