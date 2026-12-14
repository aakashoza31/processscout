import math

import sand3d as s3d


def support_yoke_alone():
    b0 = support_yoke_body()
    return s3d.assembly("support_yoke_alone", b0)


def support_yoke_body():
    return s3d.group(
        "support_yoke_body",
        s3d.transform(support_yoke("support_yoke"), x=0, y=0, z=90, rx=0, ry=0, rz=0),
    )


def support_yoke(
    name,
    width=120,
    depth=48,
    height=180,
    upper_length=25,
    lower_length=19,
    lower_d=32,
    upper_bore=22,
    lower_bore=16,
    rail_thickness=10,
    bridge_top=-18,
    bridge_bottom=-48,
    flange=4,
):
    upper_z = height / 2 - depth / 2
    lower_z = -height / 2 + lower_d / 2
    upper_x = (width - upper_length) / 2
    lower_x = upper_x - (upper_length - lower_length) / 2
    rail = s3d.loft(
        name,
        s3d.station(lower_z + lower_d / 2 - flange, rail_thickness, lower_d, x=lower_x),
        s3d.station(bridge_bottom, rail_thickness, lower_d + flange, x=lower_x),
        s3d.station(0, rail_thickness, depth - rail_thickness, x=lower_x),
        s3d.station(upper_z - depth / 2 + flange, rail_thickness, depth - flange, x=lower_x),
    )
    opposite = s3d.transform(s3d.copy(rail), mirror="x")
    bridge = crossbar(upper_x * 2 - rail_thickness, lower_d, bridge_bottom, bridge_top, flange)
    upper = end_eye("upper", depth, upper_length, upper_bore, upper_x, upper_z)
    upper_left = end_eye("upper_left", depth, upper_length, lower_bore, -upper_x, upper_z)
    lower = end_eye("lower", lower_d, lower_length, lower_bore, lower_x, lower_z)
    lower_left = s3d.transform(s3d.copy(lower), mirror="x")
    return s3d.join(rail, opposite, bridge, upper, upper_left, lower, lower_left)


def end_eye(name, diameter, length, bore, x, z):
    eye = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90, x=x, z=z)
    return s3d.hole(eye, bore, on=s3d.bbox(eye, "+X"))


def crossbar(length, depth, bottom, top, thickness):
    web = s3d.at(
        s3d.extrude("web", s3d.rect(length, thickness), top - bottom, both=True),
        z=(top + bottom) / 2,
    )
    flange_top = s3d.at(
        s3d.extrude("flange", s3d.rect(length, depth, r=thickness / 2), thickness, both=True),
        z=top - thickness / 2,
    )
    flange_bottom = s3d.at(s3d.copy(flange_top), z=bottom + thickness / 2)
    return s3d.join(web, flange_top, flange_bottom)
