import math

import sand3d as s3d


def retaining_collar_alone():
    b0 = retaining_collar_body()
    return s3d.assembly("retaining_collar_alone", b0)


def retaining_collar_body():
    return s3d.group(
        "retaining_collar_body",
        s3d.transform(retaining_collar("retaining_collar"), x=0, y=0, z=23.82, rx=0, ry=0, rz=0),
    )


def retaining_collar(
    name, length=13.5, outer_d=44, bore_d=14.2, fillet_r=1.75, groove_ring_d=34, groove_start=-0.25
):
    ob = turned_profile(name, length, outer_d, fillet_r, groove_ring_d, groove_start)
    s3d.hole(ob, bore_d)
    return s3d.at(ob, ry=90)


def turned_profile(name, length, outer_d, radius, groove_d, groove_start):
    outer = outer_d / 2
    shoulder = outer - radius
    root = groove_d / 2
    far_wall = groove_start + 2 * radius
    profile = s3d.poly(
        [
            (0, -length / 2),
            (outer, -length / 2),
            (outer, groove_start - radius),
            s3d.arc(center=(shoulder, groove_start - radius), r=radius, start=0, end=90),
            (root, groove_start),
            s3d.arc(center=(root, groove_start + radius), r=radius, start=270, end=90),
            (shoulder, far_wall),
            s3d.arc(center=(shoulder, far_wall + radius), r=radius, start=270, end=450),
            (0, length / 2),
        ]
    )
    return s3d.revolve(name, profile)
