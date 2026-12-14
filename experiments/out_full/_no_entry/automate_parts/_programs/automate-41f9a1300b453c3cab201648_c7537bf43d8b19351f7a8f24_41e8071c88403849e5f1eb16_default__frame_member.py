import math

import sand3d as s3d


def frame_member_alone():
    b0 = frame_member_body()
    return s3d.assembly("frame_member_alone", b0)


def frame_member_body():
    return s3d.group(
        "frame_member_body",
        s3d.transform(frame_member("frame_member"), x=0, y=0, z=230.72, rx=0, ry=0, rz=0),
    )


def frame_member(name, width=313.19, depth=240.55, height=461.45, plate_t=5, rod_d=12):
    top = height / 2 - plate_t
    a = (73, depth / 2 - rod_d / 2, top)
    c = (106, -48, top)
    plate = s3d.at(
        s3d.extrude(
            name, s3d.poly([(a[0], a[1]), (width / 2, -85), (c[0], c[1]), (67, 55)]), plate_t
        ),
        z=top,
    )
    brace = bent_brace("brace", a, c, width, depth, height, rod_d)
    return s3d.join(plate, brace)


def bent_brace(name, a, c, width, depth, height, diameter):
    path = [
        a,
        (-width / 2 + diameter / 2, -85, -height / 2 + 22),
        (-140, -depth / 2 + diameter / 2, -height / 2 + diameter / 2),
        c,
    ]
    return s3d.wire(name, path, diameter, fillet=diameter)
