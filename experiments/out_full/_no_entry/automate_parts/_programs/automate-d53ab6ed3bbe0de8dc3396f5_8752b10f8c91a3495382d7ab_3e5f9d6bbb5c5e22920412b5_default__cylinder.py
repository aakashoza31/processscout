import math

import sand3d as s3d


def cylinder_alone():
    b0 = cylinder_body()
    return s3d.assembly("cylinder_alone", b0)


def cylinder_body():
    return s3d.group(
        "cylinder_body",
        s3d.transform(cylinder("cylinder"), x=0, y=0, z=45.59, rx=0, ry=0, rz=0),
    )


def cylinder(
    name,
    bore=25.4,
    body_d=38.1,
    flange_d=58.66,
    height=91.19,
    neck_d=35.56,
    shoulder_d=44.45,
    flange_t=3.17,
    head_flat=50.8,
    corner=5.08,
    top_bore=19.05,
    crown_d=23.46,
    port_d=6.35,
    relief=1.59,
):
    bottom = -height / 2
    flange_top = 13.205
    flange_bottom = flange_top - flange_t
    shoulder_bottom = -2.67
    neck_bottom = -32.89
    neck_top = -17.65
    profile = [
        (0, bottom),
        (body_d / 2 - relief, bottom),
        (body_d / 2, bottom + relief),
        (body_d / 2, neck_bottom),
        (neck_d / 2, neck_bottom),
        (neck_d / 2, neck_top),
        (body_d / 2, neck_top),
        (body_d / 2, shoulder_bottom),
        (shoulder_d / 2, shoulder_bottom),
        (shoulder_d / 2, flange_bottom),
        (flange_d / 2, flange_bottom),
        (flange_d / 2, flange_top),
        (0, flange_top),
    ]
    part = s3d.revolve(name, profile)
    part = hex_head(part, head_flat, corner, flange_top, height / 2, crown_d)
    part = central_bore(part, bore, top_bore, height, bottom, corner)
    part = ring_relief(part, body_d, relief, neck_bottom - port_d / 2)
    part = ring_relief(part, body_d, relief, neck_top + port_d / 2)
    part = radial_port(part, port_d, body_d / 2, -7.43)
    part = radial_port(part, port_d, neck_d / 2, (neck_top + neck_bottom) / 2)
    return part


def hex_head(part, flat, corner, base, top, crown_d):
    height = top - base
    head = s3d.extrude(
        "head",
        s3d.offset(s3d.polygon(6, (flat - 2 * corner) / math.cos(math.radians(30))), corner),
        height,
    )
    head = s3d.at(head, z=base, rz=30)
    roof = s3d.at(
        s3d.cone("roof", crown_d + 2 * height * math.tan(math.radians(60)), height, d2=crown_d),
        z=base,
    )
    return s3d.join(part, s3d.intersect(head, roof))


def central_bore(part, bore, top_bore, height, bottom, floor_t):
    floor = bottom + floor_t
    transition = 25.91
    taper_h = (bore - top_bore) / 2 / math.tan(math.radians(30))
    tool = s3d.revolve(
        "bore_profile",
        [
            (0, floor),
            (bore / 2, floor),
            (bore / 2, transition),
            (top_bore / 2, transition + taper_h),
            (top_bore / 2, height / 2 + 1),
            (0, height / 2 + 1),
        ],
    )
    return s3d.cut(part, tool)


def ring_relief(part, diameter, radius, z):
    tool = s3d.at(s3d.torus("relief", diameter, 2 * radius), z=z)
    return s3d.cut(part, tool)


def radial_port(part, diameter, radius, z):
    return s3d.hole(part, diameter, on=s3d.Frame((radius, 0, z), (1, 0, 0)), depth=radius)
