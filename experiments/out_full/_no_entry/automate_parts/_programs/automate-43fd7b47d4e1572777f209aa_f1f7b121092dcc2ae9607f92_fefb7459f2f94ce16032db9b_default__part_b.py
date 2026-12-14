import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    w=127,
    d=76.2,
    h=38.1,
    bore_d=20.32,
    bore_len=25.4,
    step_x=25.4,
    bore_x=-46.99,
    bore_y=-1.27,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    body = underside_relief(body, w, d, h - bore_len, step_x, h)
    return plate_bore(body, bore_d, bore_len, bore_x, bore_y)


def underside_relief(body, w, d, depth, step_x, h):
    relief_w = w / 2 + step_x
    tool = s3d.at(
        s3d.extrude("relief", s3d.rect(relief_w, d), depth), x=(step_x - w / 2) / 2, z=-h / 2
    )
    return s3d.cut(body, tool)


def plate_bore(body, diameter, depth, x, y):
    return s3d.hole(body, diameter, on=body.face("top").move(x=x, y=y), depth=depth)
