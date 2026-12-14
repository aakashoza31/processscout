import math

import sand3d as s3d


def hinge_leaf_alone():
    b0 = hinge_leaf_body()
    return s3d.assembly("hinge_leaf_alone", b0)


def hinge_leaf_body():
    return s3d.group(
        "hinge_leaf_body",
        s3d.transform(hinge_leaf("hinge_leaf"), x=0, y=0, z=44.45, rx=0, ry=0, rz=0),
    )


def hinge_leaf(
    name,
    w=42.47,
    t=4.37,
    h=88.9,
    sheet=2.22,
    corner=6.35,
    hole_d=7.01,
    sink_d=9.55,
    hole_x=3.78,
    middle_x=12.34,
    hole_z=35.71,
):
    right = w / 2
    bend_x = -14.66
    front = -t / 2
    back = front + sheet
    outline = s3d.poly(
        [
            (bend_x, -h / 2),
            (right - corner, -h / 2),
            s3d.arc(center=(right - corner, -h / 2 + corner), r=corner, start=270, end=360),
            (right, h / 2 - corner),
            s3d.arc(center=(right - corner, h / 2 - corner), r=corner, start=0, end=90),
            (bend_x, h / 2),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, sheet), rx=90, y=back)
    lip = bent_edge(bend_x, back, sheet, h, w, t)
    s3d.join(plate, lip)
    mounting_holes(plate, hole_d, sink_d, hole_x, middle_x, hole_z, front)
    return plate


def bent_edge(x, back, sheet, h, w, t):
    radius = 5.08
    angle = 21.3
    dx = radius * math.sin(math.radians(angle))
    dy = radius * (1 - math.cos(math.radians(angle)))
    profile = s3d.poly(
        [
            (x, back),
            s3d.arc(center=(x, back + radius), r=radius, start=270, end=270 - angle),
            (-w / 2, t / 2),
            s3d.arc(center=(-23.22, -2.97), r=5.53, start=69, end=20),
            (x - dx, back - sheet + dy),
            s3d.arc(center=(x, back - sheet + radius), r=radius, start=270 - angle, end=270),
        ]
    )
    return s3d.extrude("bent_edge", profile, h, both=True)


def mounting_holes(ob, d, sink, x, middle, pitch, front):
    outer = s3d.Frame((x, front, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(ob, d, csk=(sink, 90), on=s3d.grid(1, 2, 0, 2 * pitch, on=outer))
    s3d.hole(
        ob, d, csk=(sink, 90), on=s3d.Frame((middle, front, 0), normal=(0, -1, 0), up=(0, 0, 1))
    )
