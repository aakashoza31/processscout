import math

import sand3d as s3d


def crank_link_alone():
    b0 = crank_link_body()
    return s3d.assembly("crank_link_alone", b0)


def crank_link_body():
    return s3d.group(
        "crank_link_body",
        s3d.transform(crank_link("crank_link"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def crank_link(
    name, w=44.1, d=38.66, t=10, hole_d=5, end_d=20, small_d=13.34, inner_d=30.82, sweep_d=59.49
):
    a = (-w / 2 + small_d / 2, -d / 2 + small_d / 2)
    b = (w / 2 - end_d / 2, d / 2 - end_d / 2)
    c = (b[0] - (end_d + inner_d) / 2, b[1])
    o = (-17.49, 10.32)
    theta = math.degrees(math.atan2(c[1] - a[1], c[0] - a[0]))
    phi = math.degrees(math.atan2(b[1] - o[1], b[0] - o[0])) - math.degrees(
        math.acos((sweep_d - end_d) / 2 / math.dist(o, b))
    )
    outline = s3d.poly(
        [
            s3d.arc(center=a, r=small_d / 2, start=theta, end=theta + 180),
            s3d.arc(center=o, r=sweep_d / 2, start=theta + 180, end=phi + 360),
            point_on_circle(b, end_d / 2, phi),
            s3d.arc(center=b, r=end_d / 2, start=phi, end=180),
            s3d.arc(center=c, r=inner_d / 2, start=0, end=theta - 180),
        ]
    )
    link = s3d.extrude(name, outline, t, both=True)
    return drill_ends(link, hole_d, a, b)


def point_on_circle(center, r, angle):
    return (
        center[0] + r * math.cos(math.radians(angle)),
        center[1] + r * math.sin(math.radians(angle)),
    )


def drill_ends(link, diameter, a, b):
    return s3d.hole(link, diameter, on=[a, b])
