import math

import sand3d as s3d


def split_shaft_collar_alone():
    b0 = split_shaft_collar_body()
    return s3d.assembly("split_shaft_collar_alone", b0)


def split_shaft_collar_body():
    return s3d.group(
        "split_shaft_collar_body",
        s3d.transform(split_shaft_collar("split_shaft_collar"), x=0, y=0, z=5.5, rx=0, ry=0, rz=0),
    )


def split_shaft_collar(
    name,
    outer_d=10.16,
    bore_d=5.08,
    width=5.08,
    slot_bottom=-0.82,
    slot_top=1.01,
    screw_d=1.02,
    screw_x=3.81,
    screw_y=-0.17,
    rim_r=0.61,
    axis_x=0.04,
    relief_x=2.87,
    lower_d=0.52,
    upper_d=0.54,
    upper_z=0.94,
):
    body = s3d.extrude(name, s3d.circle(outer_d), width, both=True)
    body = round_rims(body, rim_r)
    body = s3d.at(body, rx=90, x=axis_x)
    s3d.hole(body, bore_d, on=s3d.Frame((axis_x, -width / 2, 0), normal=(0, -1, 0)))
    split_collar(body, outer_d, width, slot_bottom, slot_top)
    s3d.hole(body, screw_d, on=s3d.Frame((screw_x, screw_y, outer_d / 2)))
    relief_bore(body, lower_d, relief_x, slot_bottom, width)
    relief_bore(body, upper_d, relief_x, upper_z, width)
    return body


def round_rims(body, radius):
    return s3d.fillet(body, radius, edges="top bottom")


def split_collar(body, diameter, width, bottom, top):
    tool = s3d.at(s3d.box("split", diameter, width * 2, top - bottom), x=diameter / 2, z=bottom)
    return s3d.cut(body, tool)


def relief_bore(body, diameter, x, z, width):
    return s3d.hole(body, diameter, on=s3d.Frame((x, -width / 2, z), normal=(0, -1, 0)))
