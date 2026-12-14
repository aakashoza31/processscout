import math

import sand3d as s3d


def mounting_clip_alone():
    b0 = mounting_clip_body()
    return s3d.assembly("mounting_clip_alone", b0)


def mounting_clip_body():
    return s3d.group(
        "mounting_clip_body",
        s3d.transform(mounting_clip("mounting_clip"), x=0, y=0, z=5.18, rx=0, ry=0, rz=0),
    )


def mounting_clip(name, w=3.0, d=13.42, h=9.917, radius=2.0, recess_depth=0.75):
    half = s3d.extrude(name, s3d.rect(h, d, r=radius), w / 2, taper=45)
    half = s3d.at(half, ry=90, x=-w / 2)
    other = s3d.transform(s3d.copy(half), mirror="x")
    body = s3d.join(half, other)
    front_recess(body, d, h, w, recess_depth)
    return body


def front_recess(body, d, h, w, depth):
    tool = s3d.extrude("recess", s3d.rect(h - w, d - w), depth, taper=45)
    tool = s3d.at(tool, ry=-90, x=w / 2)
    return s3d.cut(body, tool)
