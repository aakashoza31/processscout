import math

import sand3d as s3d


def fluted_grip_alone():
    b0 = fluted_grip_body()
    return s3d.assembly("fluted_grip_alone", b0)


def fluted_grip_body():
    return s3d.group(
        "fluted_grip_body",
        s3d.transform(fluted_grip("fluted_grip"), x=0, y=0, z=23.34, rx=0, ry=0, rz=0),
    )


def fluted_grip(
    name,
    diameter=80.46,
    height=41.32,
    top=23.33,
    bore_d=68.26,
    bore_depth=35.1,
    shaft_length=36.03,
    flute_count=25,
    flute_d=8,
    flute_tip=5.07,
    flute_radius=38.93,
    flute_length=27.94,
    underside=37.46,
    step=1.5,
    rim_step=2.22,
    bevel_angle=37.64,
    pad_width=12,
    pad_length=32,
):
    bottom = top - height
    shoulder = top - shaft_length
    outer_radius = diameter / 2 - (shoulder - bottom) * math.tan(math.radians(bevel_angle))
    profile = s3d.poly(
        [
            (0, bottom + step),
            (underside / 2, bottom + step),
            (underside / 2 + step / math.tan(math.radians(47.5)), bottom),
            (outer_radius, bottom),
            (diameter / 2, shoulder),
            (diameter / 2, top),
            (0, top),
        ]
    )
    body = s3d.revolve(name, profile)
    add_flutes(body, flute_count, flute_radius, flute_d, flute_tip, flute_length, top)
    underside_reliefs(body, pad_width, pad_length, flute_radius, bottom, rim_step)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Z"), depth=bore_depth)
    return body


def add_flutes(body, count, radius, diameter, tip, length, top):
    rib = s3d.cone("flute", tip, length, d2=diameter)
    ribs = s3d.at(rib, on=s3d.ring(count, radius, start=90), z=top - length)
    s3d.join(body, ribs)


def underside_reliefs(body, width, length, radius, bottom, depth):
    tool = s3d.extrude("relief", s3d.slot(length, width), depth)
    tools = s3d.at(tool, on=s3d.ring(6, radius, start=90), z=bottom)
    s3d.cut(body, tools)
