import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=23.25, rx=0, ry=0, rz=0),
    )


def mounting_base(
    name,
    w=147.92,
    d=187.94,
    h=46.5,
    plate=25,
    groove_depth=10,
    groove_pitch=50,
    groove_width=20.56,
    undercut=2.5,
    stop_start=67.21,
    stop_front=82.02,
    stop_left=-45.3,
    stop_right=25.45,
    end_left=56.05,
    hole_d=6.35,
    hole_x=-46.4,
    hole_y=29.71,
    hole_dx=7.56,
    hole_dy=81.4,
):
    bottom = -h / 2
    top = bottom + plate
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=5), plate), z=bottom)
    base = dovetails(base, d, top, groove_depth, groove_width, undercut, groove_pitch, -9.25)
    stop_top = h / 2 - 1.5
    stop_profile = s3d.poly(
        [
            (stop_start, top - groove_depth),
            (d / 2, top - groove_depth),
            (d / 2, top),
            (stop_front, stop_top),
            (stop_start, stop_top),
        ]
    )
    stop = s3d.extrude(
        "rear stop",
        stop_profile,
        stop_right - stop_left,
        on=s3d.Frame((stop_left, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    end = s3d.extrude(
        "end stop",
        stop_profile,
        w / 2 - end_left,
        on=s3d.Frame((end_left, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)),
    )
    s3d.join(base, stop, end)
    s3d.hole(
        base, hole_d, on=s3d.grid(2, 2, hole_dx, hole_dy, on=s3d.Frame((hole_x, hole_y, stop_top)))
    )
    return base


def dovetails(base, length, top, depth, width, undercut, pitch, center):
    profile = s3d.poly(
        [
            (-width / 2, top + depth),
            (width / 2, top + depth),
            (width / 2, top),
            (width / 2 + undercut, top - depth),
            (-width / 2 - undercut, top - depth),
            (-width / 2, top),
        ]
    )
    cutter = s3d.extrude("dovetail", profile, length + 2, both=True)
    cutter = s3d.at(
        cutter, rx=90, on=s3d.grid(2, 1, pitch, on=s3d.Frame((center + pitch / 2, 0, 0)))
    )
    return s3d.cut(base, cutter)
