import math

import sand3d as s3d


def pinion_alone():
    b0 = pinion_body()
    return s3d.assembly("pinion_alone", b0)


def pinion_body():
    return s3d.group(
        "pinion_body",
        s3d.transform(pinion("pinion"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def pinion(
    name,
    d=20,
    h=10,
    bore=5,
    socket_flat=9,
    recess_d=12,
    recess_depth=2,
    base=4,
    scallop_d=4,
    rounding=0.5,
):
    part = s3d.extrude(name, s3d.circle(d), h, both=True)
    part = scallops(part, scallop_d, d / 2, rounding)
    part = stepped_socket(part, bore, socket_flat, recess_d, h, base, recess_depth)
    return part


def scallops(part, diameter, radius, rounding):
    part = s3d.hole(part, diameter, on=s3d.ring(12, radius))
    return s3d.fillet(part, rounding)


def stepped_socket(part, bore, flats, recess_d, height, base, recess_depth):
    part = s3d.hole(part, bore)
    socket_profile = s3d.polygon(6, flats / math.cos(math.radians(30)))
    tool = s3d.at(
        s3d.extrude("hex socket", socket_profile, height - base), z=-height / 2 + base, rz=30
    )
    part = s3d.cut(part, tool)
    return s3d.hole(part, recess_d, on=s3d.bbox(part, "+Z"), depth=recess_depth)
