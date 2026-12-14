import math

import sand3d as s3d


def lower_blade_alone():
    b0 = lower_blade_body()
    return s3d.assembly("lower_blade_alone", b0)


def lower_blade_body():
    return s3d.group(
        "lower_blade_body",
        s3d.transform(lower_blade("lower_blade"), x=0, y=0, z=4.38, rx=0, ry=0, rz=0),
    )


def lower_blade(
    name,
    w=26.58,
    length=121.65,
    t=8.76,
    pivot_x=6.42,
    pivot_y=23.79,
    pivot_d=16,
    plate_t=3,
    grip_t=5,
    neck_w=6,
):
    hub = s3d.at(s3d.extrude(name, s3d.circle(pivot_d), plate_t), x=pivot_x, y=pivot_y, z=-plate_t)
    limit = s3d.at(
        s3d.extrude("limit", s3d.rect(neck_w * 2, pivot_d), plate_t),
        x=pivot_x,
        y=pivot_y,
        z=-plate_t,
    )
    hub = s3d.intersect(hub, limit)
    s3d.hole(hub, neck_w, on=s3d.Frame((pivot_x, pivot_y, 0)))
    path = s3d.spline(
        [(pivot_x - neck_w / 2, 14, 0), (-3, 0, 0), (-9, -18, 0), (-10, -33, 0), (-5, -59, 0)],
        tangents=((-0.5, -1, 0), (0.3, -1, 0)),
    )
    handle = s3d.extrude("handle", s3d.stroke(path, grip_t), grip_t, both=True)
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(neck_w, grip_t), plate_t * 2, both=True),
        x=pivot_x - neck_w / 2,
        y=14,
    )
    blade = cutting_tip("blade", pivot_x, pivot_y + neck_w, length / 2, neck_w, plate_t)
    return s3d.join(hub, handle, neck, blade)


def cutting_tip(name, x, y, end, width, thickness):
    blank = s3d.extrude(
        name, s3d.poly([(x, y), (x + width, y), (x, end)]), thickness * 2, both=True
    )
    side = s3d.extrude(
        "taper", s3d.poly([(y, -thickness), (y, thickness), (end, 0)]), width * 2, both=True
    )
    side = s3d.at(side, rx=90, rz=90, x=x + width / 2)
    return s3d.intersect(blank, side)
