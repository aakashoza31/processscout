import math

import sand3d as s3d


def right_crank_alone():
    b0 = right_crank_body()
    return s3d.assembly("right_crank_alone", b0)


def right_crank_body():
    return s3d.group(
        "right_crank_body",
        s3d.transform(right_crank("right_crank"), x=0, y=0, z=24.91, rx=0, ry=0, rz=0),
    )


def right_crank(name, w=8, d=31.81, h=49.81, plate=3, radius=5, pin_d=2):
    z0 = -h / 2
    yl = -d / 2
    a = yl + radius
    b = a + radius
    c = b + 2 * radius + 2
    top = z0 + 8 * radius
    profile = s3d.poly(
        [
            (a, z0),
            (c - radius, z0),
            s3d.arc(center=(c - radius, z0 + radius), r=radius, start=270, end=360),
            (c, top - 2 * radius),
            (c + 1, top - 2 * radius),
            s3d.arc(center=(c + 1, top - radius), r=radius, start=270, end=450),
            (b + radius, top),
            s3d.arc(center=(b + radius, top - radius), r=radius, start=90, end=180),
            (b, z0 + 4 * radius),
            s3d.arc(center=(a, z0 + 4 * radius), r=radius, start=0, end=-90),
            s3d.arc(center=(a, z0 + 2 * radius), r=radius, start=90, end=180),
            (yl, z0 + radius),
            s3d.arc(center=(a, z0 + radius), r=radius, start=180, end=270),
        ]
    )
    frame = s3d.Frame((w / 2 - plate, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    crank = s3d.extrude(name, profile, plate, on=frame)
    leaf = crank_leaf("leaf", w, plate, c, top, radius)
    pin = s3d.at(
        s3d.cylinder("pin", pin_d, w - plate - 2),
        x=-w / 2 + 2,
        y=c + pin_d,
        z=top - radius + pin_d / 4,
        ry=90,
    )
    return s3d.join(crank, leaf, pin)


def crank_leaf(name, w, t, y, z, r):
    outline = s3d.spline(
        [
            (y, z - r),
            (y - r / 4, z - r / 2),
            (y + r / 4, z + r),
            (y + r, z + 2 * r),
            (y + 1.5 * r, z + 1.8 * r),
            (y + 1.8 * r, z + r / 2),
            (y + 1.5 * r, z - r / 2),
            (y + r / 2, z - r),
        ],
        closed=True,
    )
    return s3d.extrude(
        name, outline, t - 1, on=s3d.Frame((-w / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    )
