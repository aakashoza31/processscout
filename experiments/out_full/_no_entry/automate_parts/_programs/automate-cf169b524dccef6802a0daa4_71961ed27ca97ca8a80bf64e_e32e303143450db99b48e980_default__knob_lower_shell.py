import math

import sand3d as s3d


def knob_lower_shell_alone():
    b0 = knob_lower_shell_body()
    return s3d.assembly("knob_lower_shell_alone", b0)


def knob_lower_shell_body():
    return s3d.group(
        "knob_lower_shell_body",
        s3d.transform(knob_lower_shell("knob_lower_shell"), x=0, y=0, z=16.25, rx=0, ry=0, rz=0),
    )


def knob_lower_shell(name, diameter=65, bore_d=17.5, roof_depth=17.5):
    radius = diameter / 2
    cap = s3d.at(s3d.sphere(name, diameter), z=-radius / 2)
    trim = s3d.at(s3d.box("trim", diameter * 2, diameter * 2, radius), z=-radius / 2)
    cap = s3d.intersect(cap, trim)
    return underside_bore(cap, bore_d, radius, roof_depth)


def underside_bore(ob, diameter, radius, roof_depth):
    entry = s3d.Frame(origin=(0, 0, -radius / 2), normal=(0, 0, -1))
    return s3d.hole(ob, diameter, on=entry, depth=radius - roof_depth)
