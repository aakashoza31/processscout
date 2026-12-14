import math

import sand3d as s3d


def gusset_bracket_alone():
    b0 = gusset_bracket_body()
    return s3d.assembly("gusset_bracket_alone", b0)


def gusset_bracket_body():
    return s3d.group(
        "gusset_bracket_body",
        s3d.transform(gusset_bracket("gusset_bracket"), x=0, y=0, z=8.45, rx=0, ry=0, rz=0),
    )


def gusset_bracket(name, width=30.09, depth=11.03, height=16.9):
    t = 1
    base_depth = depth - t
    half = width / 2
    bottom = -height / 2 + t
    top = height / 2
    shoulder = (top - bottom) * 0.83
    top_half = half - shoulder
    base = s3d.at(
        s3d.extrude("base", s3d.rect(width, base_depth), t, both=True),
        y=-t / 2,
        z=-height / 2 + t / 2,
    )
    outline = s3d.poly([(-half, bottom), (half, bottom), (top_half, top), (-top_half, top)])
    wall_y = depth / 2 - t / 2 - 0.01
    wall = s3d.at(s3d.extrude("wall", outline, t, both=True), rx=90, y=wall_y)
    bore_frame = s3d.Frame(origin=(-0.05, wall_y, 4.25), normal=(0, 1, 0), up=(0, 0, 1))
    s3d.hole(wall, 5, on=bore_frame)
    s3d.join(base, wall)
    return base
