import math

import sand3d as s3d


def rack_panel_alone():
    b0 = rack_panel_body()
    return s3d.assembly("rack_panel_alone", b0)


def rack_panel_body():
    return s3d.group(
        "rack_panel_body",
        s3d.transform(rack_panel("rack_panel"), x=0, y=0, z=711.2, rx=0, ry=0, rz=0),
    )


def rack_panel(name, width=508, thickness=19.05, height=1422.4, radius=50.8, corner=12.7):
    x = width / 2
    z = height / 2
    inner = x - 2 * radius
    cx = inner - radius
    lower = -z + 2.5 * radius
    middle = -radius
    upper = z - 2 * radius
    p = rack_outline(x, z, inner, cx, lower, middle, upper, radius, corner)
    plate = s3d.extrude(name, p, thickness, both=True)
    return s3d.at(plate, rx=90)


def rack_outline(x, z, inner, cx, lower, middle, upper, r, corner):
    return s3d.poly(
        [
            (-inner, z),
            (x, z),
            (x, -z),
            (-x, -z),
            (-x, lower),
            (cx, lower),
            s3d.arc(center=(cx, lower + r), r=r, start=-90, end=0),
            (inner, middle - r),
            s3d.arc(center=(cx, middle - r), r=r, start=0, end=90),
            (-x + r / 2, middle),
            (-x, 2 * r),
            (-x + 1.5 * r, 2 * r),
            (-x + 1.75 * r, r / 2),
            (cx, r / 2),
            s3d.arc(center=(cx, 1.5 * r), r=r, start=-90, end=0),
            (inner, upper - r),
            s3d.arc(center=(cx, upper - r), r=r, start=0, end=90),
            (-inner, upper),
        ],
        fillet=corner,
    )
