import math

import sand3d as s3d


def clamp_half_alone():
    b0 = clamp_half_body()
    return s3d.assembly("clamp_half_alone", b0)


def clamp_half_body():
    return s3d.group(
        "clamp_half_body",
        s3d.transform(clamp_half("clamp_half"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def clamp_half(
    name, w=15, d=8, h=15, outer_d=22, inner_d=18, eye_d=4, pin_d=2, bore_d=2.2, bevel=0.1
):
    cx = w / 2 - eye_d / 2
    cz = -h / 2 + eye_d / 2
    profile = s3d.poly(
        [
            s3d.arc(center=(cx, cz), r=outer_d / 2, start=90, end=180),
            (cx - inner_d / 2, cz),
            s3d.arc(center=(cx, cz), r=inner_d / 2, start=180, end=90),
        ]
    )
    strap = s3d.extrude(name, profile, d, both=True)
    # Work in the X/Z drawing plane, with the extrusion becoming Y.
    lower_trim = end_relief(name + "_lower_relief", w, h, inner_d, -cx, -cz, d / 2)
    lower_trim = s3d.at(lower_trim, z=d / 4)
    upper_trim = s3d.at(
        end_relief(name + "_upper_relief", w, h, inner_d, -cx, -cz, d / 2), z=-d / 4
    )
    # Restrict the circular relief to one end of the strap per axial half.
    lower_window = s3d.at(s3d.extrude("lower_window", s3d.rect(w * 2, h), d, both=True), y=-h / 2)
    upper_window = s3d.at(s3d.extrude("upper_window", s3d.rect(w, h * 2), d, both=True), x=w / 2)
    lower_trim = s3d.intersect(lower_trim, lower_window)
    upper_trim = s3d.intersect(upper_trim, upper_window)
    strap = s3d.cut(strap, lower_trim, upper_trim)
    low = s3d.at(s3d.cylinder("eye", eye_d, d / 2), x=-cx, y=cz, z=-d / 2)
    high = s3d.at(s3d.cylinder("hinge", eye_d, d / 2), x=cx, y=-cz)
    pin = s3d.at(s3d.cylinder("pin", pin_d, d / 2), x=cx, y=-cz, z=-d / 2)
    strap = s3d.join(strap, low, high, pin)
    strap = hinge_bore(strap, bore_d, -cx, cz)
    strap = s3d.at(strap, rx=90)
    return strap


def end_relief(name, w, h, diameter, x, y, depth):
    block = s3d.extrude(name, s3d.rect(w * 2, h * 2), depth, both=True)
    return s3d.hole(block, diameter, on=(x, y))


def hinge_bore(ob, diameter, x, y):
    return s3d.hole(ob, diameter, on=(x, y))
