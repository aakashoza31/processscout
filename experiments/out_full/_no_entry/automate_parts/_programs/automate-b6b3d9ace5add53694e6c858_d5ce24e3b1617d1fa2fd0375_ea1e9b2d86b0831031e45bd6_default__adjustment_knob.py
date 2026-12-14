import math

import sand3d as s3d


def adjustment_knob_alone():
    b0 = adjustment_knob_body()
    return s3d.assembly("adjustment_knob_alone", b0)


def adjustment_knob_body():
    return s3d.group(
        "adjustment_knob_body",
        s3d.transform(adjustment_knob("adjustment_knob"), x=0, y=0, z=8.06, rx=0, ry=0, rz=0),
    )


def adjustment_knob(name, flats=17, height=16, crown_d=16, bore_d=10, bore_depth=13, bevel=0.75):
    radius = flats / math.sqrt(3)
    base_h = height / 2
    base = s3d.at(s3d.extrude(name, s3d.polygon(6, radius * 2), base_h), z=-base_h)
    base = bevel_hex(base, flats / 2, radius, base_h, bevel)
    crown = s3d.at(s3d.sphere(name + "_crown", crown_d), z=-crown_d / 2)
    part = s3d.join(base, crown)
    return underside_bore(part, bore_d, bore_depth, base_h)


def bevel_hex(part, flat_radius, corner_radius, height, bevel):
    envelope = s3d.revolve(
        "end_bevels",
        s3d.poly(
            [
                (0, -height),
                (flat_radius, -height),
                (corner_radius, -height + bevel),
                (corner_radius, -bevel),
                (flat_radius, 0),
                (0, 0),
            ]
        ),
    )
    return s3d.intersect(part, envelope)


def underside_bore(part, diameter, depth, base_h):
    return s3d.hole(part, diameter, depth=depth, on=s3d.Frame((0, 0, -base_h), normal=(0, 0, -1)))
