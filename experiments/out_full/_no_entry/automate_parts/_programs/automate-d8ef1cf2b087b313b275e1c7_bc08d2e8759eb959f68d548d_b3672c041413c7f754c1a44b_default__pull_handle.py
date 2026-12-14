import math

import sand3d as s3d


def pull_handle_alone():
    b0 = pull_handle_body()
    return s3d.assembly("pull_handle_alone", b0)


def pull_handle_body():
    return s3d.group(
        "pull_handle_body",
        s3d.transform(pull_handle("pull_handle"), x=0, y=0, z=8.37, rx=0, ry=0, rz=0),
    )


def pull_handle(
    name,
    width=23.72,
    length=114.3,
    height=16.74,
    thickness=1.5,
    tab_length=19.05,
    corner_radius=5.08,
    bend_radius=3,
    opening_edge=3.92,
):
    left = -width / 2
    right = width / 2
    end = length / 2
    shoulder = end - tab_length
    top = height / 2
    bend_x = right - bend_radius
    bend_z = top - bend_radius
    outline = s3d.poly(
        [
            (left, -end + corner_radius),
            s3d.arc(
                center=(left + corner_radius, -end + corner_radius),
                r=corner_radius,
                start=180,
                end=270,
            ),
            (bend_x, -end),
            (bend_x, -shoulder),
            (opening_edge, -shoulder),
            (opening_edge, shoulder),
            (bend_x, shoulder),
            (bend_x, end),
            (left + corner_radius, end),
            s3d.arc(
                center=(left + corner_radius, end - corner_radius),
                r=corner_radius,
                start=90,
                end=180,
            ),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, thickness), z=top - thickness)
    tab = bent_tab(right, end, shoulder, top, height, thickness, bend_radius, corner_radius)
    twin = s3d.transform(s3d.copy(tab), mirror="y")
    return s3d.join(plate, tab, twin)


def bent_tab(right, end, shoulder, top, height, thickness, bend_radius, corner_radius):
    cx = right - bend_radius
    cz = top - bend_radius
    inner = bend_radius - thickness
    profile = s3d.poly(
        [
            (cx, cz + bend_radius),
            s3d.arc(center=(cx, cz), r=bend_radius, start=90, end=0),
            (cx + inner, cz),
            s3d.arc(center=(cx, cz), r=inner, start=0, end=90),
        ]
    )
    bend = s3d.at(s3d.extrude("bend", profile, end - shoulder), rx=90, y=end)
    bottom = -height / 2
    shape = s3d.poly(
        [
            (shoulder, cz),
            (shoulder, bottom + corner_radius),
            s3d.arc(
                center=(shoulder + corner_radius, bottom + corner_radius),
                r=corner_radius,
                start=180,
                end=270,
            ),
            (end - corner_radius, bottom),
            s3d.arc(
                center=(end - corner_radius, bottom + corner_radius),
                r=corner_radius,
                start=270,
                end=360,
            ),
            (end, cz),
        ]
    )
    leg = s3d.at(s3d.extrude("tab", shape, thickness), rx=90, rz=90, x=right - thickness)
    return s3d.join(bend, leg)
