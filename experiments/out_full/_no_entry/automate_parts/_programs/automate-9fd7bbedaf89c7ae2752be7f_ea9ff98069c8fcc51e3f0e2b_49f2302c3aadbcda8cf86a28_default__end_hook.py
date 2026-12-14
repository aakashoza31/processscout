import math

import sand3d as s3d


def end_hook_alone():
    b0 = end_hook_body()
    return s3d.assembly("end_hook_alone", b0)


def end_hook_body():
    return s3d.group(
        "end_hook_body",
        s3d.transform(end_hook("end_hook"), x=0, y=0, z=36.08, rx=0, ry=0, rz=0),
    )


def end_hook(
    name, w=81.76, d=55.02, h=72.16, flange_d=50.8, flange_t=6.35, hook_t=12.7, round_r=5.08
):
    root_x = -24.73
    axis_z = -8.57
    flange = s3d.at(s3d.cylinder(name, flange_d, flange_t), x=root_x - flange_t, z=axis_z, ry=90)
    s3d.fillet(flange, flange_t / 4, edges="top")
    hook = hook_outline("hook", root_x, hook_t, round_r)
    rear = retaining_ring(
        "rear", bore=38.1, shaft=44.45, lip=47.63, length=9.78, straight=6.35, gap=3.17
    )
    rear = s3d.at(rear, x=-w / 2, z=axis_z, ry=90)
    web = s3d.loft(
        "web",
        s3d.station(root_x - 1, 32, hook_t, x=2, n=4),
        s3d.station(-21, 24, hook_t, x=-1, n=4),
        s3d.station(-12, 21, hook_t, x=-6.5, n=4),
        s3d.station(-4, hook_t, hook_t, x=-16, n=4),
    )
    s3d.at(web, ry=90)
    return s3d.join(flange, hook, rear, web)


def retaining_ring(name, bore, shaft, lip, length, straight, gap):
    ob = s3d.revolve(
        name,
        s3d.poly(
            [
                (bore / 2, 0),
                (lip / 2, 0),
                (shaft / 2, length - straight),
                (shaft / 2, length),
                (bore / 2, length),
            ]
        ),
    )
    tool = s3d.extrude("split", s3d.rect(lip - bore, gap), length, both=True)
    tool = s3d.at(tool, on=s3d.ring(4, (lip + bore) / 4, start=90), z=length / 2)
    return s3d.cut(ob, tool)


def hook_outline(name, root_x, t, r):
    # Centreline stations follow the tangent rise and the nineteen-millimetre crown.
    path = s3d.spline(
        [
            (root_x - 1, 0, 0),
            (-18, 0, 3),
            (-9, 0, 9),
            (-3.9, 0, 16.62),
            (3.85, 0, 25.07),
            (13.37, 0, 27.62),
            (22.9, 0, 25.07),
            (29.87, 0, 18.1),
            (32.42, 0, 8.57),
            (32.42, 0, 2.26),
        ],
        tangents=((1, 0, 0), (0, 0, -1)),
    )
    ob = s3d.sweep(name, s3d.rect(t, t, r=r), path)
    cap = s3d.at(s3d.sphere("tip", t), x=32.42, z=2.26 - t / 2)
    return s3d.join(ob, cap)
