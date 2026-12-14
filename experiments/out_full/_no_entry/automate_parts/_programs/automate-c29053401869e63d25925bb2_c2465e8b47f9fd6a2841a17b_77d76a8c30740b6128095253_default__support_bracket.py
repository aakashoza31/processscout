import math

import sand3d as s3d


def support_bracket_alone():
    b0 = support_bracket_body()
    return s3d.assembly("support_bracket_alone", b0)


def support_bracket_body():
    return s3d.group(
        "support_bracket_body",
        s3d.transform(support_bracket("support_bracket"), x=0, y=0, z=46.23, rx=0, ry=0, rz=0),
    )


def support_bracket(
    name,
    width=60,
    depth=60,
    height=90,
    plate=10,
    foot=7,
    web=6,
    edge_radius=2.5,
    bore=22,
    fixing=4.5,
    bolt=5.5,
    pitch=41.5,
    row_pitch=35,
    bolt_circle=16,
):
    bottom = -height / 2
    crown = height / 2 - width / 2
    back = depth / 2
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, crown),
            s3d.arc(center=(0, crown), r=width / 2, start=0, end=180),
            (-width / 2, bottom),
        ]
    )
    upright = s3d.at(s3d.extrude(name, profile, plate), rx=90, y=back)
    base = s3d.at(s3d.box("foot", width, depth, foot), z=bottom)
    base = round_edges(base, edge_radius)
    upright = round_edges(upright, edge_radius)
    gusset = make_web(web, bottom + foot, -depth / 6, back - plate, crown - width / 2)
    part = s3d.join(upright, base, gusset)
    part = drill_upright(part, bore, fixing, bolt_circle, back, crown, plate)
    part = s3d.hole(
        part,
        bolt,
        on=s3d.grid(2, 2, pitch, row_pitch, on=s3d.Frame((0, -plate / 2, bottom + foot))),
        depth=foot,
    )
    return part


def round_edges(ob, r):
    return s3d.fillet(ob, r)


def make_web(thickness, z, front, back, top):
    profile = s3d.poly([(front, z), (back, z), (back, top)])
    return s3d.at(s3d.extrude("gusset", profile, thickness, both=True), rx=90, rz=90)


def drill_upright(ob, bore, fixing, radius, y, z, thickness):
    frame = s3d.Frame((0, y, z), (0, 1, 0), up=(0, 0, 1))
    ob = s3d.hole(ob, bore, on=frame, depth=thickness)
    return s3d.hole(ob, fixing, on=s3d.ring(4, radius, start=45, on=frame), depth=thickness)
