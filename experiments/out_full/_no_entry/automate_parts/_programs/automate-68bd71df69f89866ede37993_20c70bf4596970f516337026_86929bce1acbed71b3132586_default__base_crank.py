import math

import sand3d as s3d


def base_crank_alone():
    b0 = base_crank_body()
    return s3d.assembly("base_crank_alone", b0)


def base_crank_body():
    return s3d.group(
        "base_crank_body",
        s3d.transform(base_crank("base_crank"), x=0, y=0, z=7.54, rx=0, ry=0, rz=0),
    )


def base_crank(
    name,
    w=100,
    d=60,
    t=15,
    arm=15,
    stem=20,
    radius=5,
    shaft_d=14,
    shaft_l=10,
    socket=8.5,
    cross_d=5,
):
    cx = w / 2 - stem / 2
    cy = -d / 2 + stem / 2
    lx = -w / 2 + arm / 2
    inner_x = cx - stem / 2 - radius
    inner_y = -d / 2 + arm + radius
    outline = s3d.poly(
        [
            (lx, -d / 2),
            (cx, -d / 2),
            s3d.arc(center=(cx, cy), r=stem / 2, start=270, end=360),
            (w / 2, d / 2 - shaft_l),
            (cx - stem / 2, d / 2 - shaft_l),
            (cx - stem / 2, inner_y),
            s3d.arc(center=(inner_x, inner_y), r=radius, start=0, end=-90),
            (lx, -d / 2 + arm),
            s3d.arc(center=(lx, -d / 2 + arm / 2), r=arm / 2, start=90, end=270),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    body = s3d.fillet(body, radius, edges="top bottom")
    body = add_socket(body, cx, d / 2, shaft_d, shaft_l, socket, cy)
    body = s3d.hole(
        body, cross_d, on=s3d.Frame((w / 2, shaft_d / 2, 0), normal=(1, 0, 0)), depth=stem / 2
    )
    return body


def add_socket(body, x, end_y, diameter, length, square, bottom):
    boss = s3d.at(s3d.cylinder("socket_boss", diameter, length), x=x, y=end_y, z=0, rx=90)
    body = s3d.join(body, boss)
    return s3d.pocket(
        body,
        s3d.rect(square, square),
        depth=end_y - bottom,
        on=s3d.Frame((x, end_y, 0), normal=(0, 1, 0)),
    )
