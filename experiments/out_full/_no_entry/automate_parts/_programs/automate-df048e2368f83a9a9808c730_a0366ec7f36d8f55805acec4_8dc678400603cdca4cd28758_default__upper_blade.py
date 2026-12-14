import math

import sand3d as s3d


def upper_blade_alone():
    b0 = upper_blade_body()
    return s3d.assembly("upper_blade_alone", b0)


def upper_blade_body():
    return s3d.group(
        "upper_blade_body",
        s3d.transform(upper_blade("upper_blade"), x=0, y=0, z=4.38, rx=0, ry=0, rz=0),
    )


def upper_blade(
    name, width=26.58, length=121.65, thickness=6, hub_d=16, hub_width=12, bore_d=6, counter_d=8
):
    hx, hy = -6.42, 23.79
    hub = s3d.at(s3d.extrude(name, s3d.circle(hub_d), thickness / 2), x=hx, y=hy)
    clip = s3d.at(s3d.extrude("flats", s3d.rect(hub_width, hub_d), thickness / 2), x=hx, y=hy)
    hub = s3d.intersect(hub, clip)
    hub = pivot_hole(hub, hx, hy, bore_d, counter_d, thickness / 2)
    tail = curved_handle(width, length, thickness, hx, hy, hub_width)
    point = s3d.extrude(
        "tip",
        s3d.poly([(hx - hub_width / 2, hy), (hx - hub_width / 2, 33), (hx, length / 2), (hx, hy)]),
        thickness,
        both=True,
    )
    return s3d.join(hub, tail, point)


def pivot_hole(ob, x, y, d, cd, t):
    return s3d.hole(ob, d, on=s3d.Frame((x, y, t)), cbore=(cd, t * 2 / 3))


def curved_handle(w, l, t, hx, hy, hw):
    # Measured stations on the inner and outer freeform edges of the handle.
    outline = s3d.poly(
        [
            (hx, hy - 8),
            (hx, hy - 13),
            (-4.4, 12),
            s3d.spline([(-4.4, 12), (2, -1), (7, -15), (9, -30), (7.5, -45), (3.5, -59)]),
            s3d.tangent_arc((7, -60)),
            s3d.spline([(7, -60), (11, -46), (12.65, -30), (10.5, -14), (5, 1), (-1.5, 14)]),
            (-0.42, 14),
            (-0.42, hy - 5),
        ]
    )
    return s3d.extrude("handle", outline, t - 1, both=True)
