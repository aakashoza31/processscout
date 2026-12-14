import math

import sand3d as s3d


def retaining_collar_alone():
    b0 = retaining_collar_body()
    return s3d.assembly("retaining_collar_alone", b0)


def retaining_collar_body():
    return s3d.group(
        "retaining_collar_body",
        s3d.transform(retaining_collar("retaining_collar"), x=0, y=0, z=6.49, rx=0, ry=0, rz=0),
    )


def retaining_collar(name, outer_d=12.98, thickness=4.97, bore_d=6.03):
    body = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(body, bore_d)
    groove_depth = 0.25
    groove_outer = 11.38
    groove_inner = 7.75
    tool_outer = s3d.extrude("groove_outer", s3d.circle(groove_outer), groove_depth, both=True)
    tool_inner = s3d.extrude("groove_inner", s3d.circle(groove_inner), groove_depth + 1, both=True)
    groove = s3d.cut(tool_outer, tool_inner)
    groove = s3d.at(groove, z=thickness / 2 - groove_depth / 2)
    other = s3d.transform(s3d.copy(groove), mirror="z")
    s3d.cut(body, groove, other)
    return s3d.at(body, rx=90)
