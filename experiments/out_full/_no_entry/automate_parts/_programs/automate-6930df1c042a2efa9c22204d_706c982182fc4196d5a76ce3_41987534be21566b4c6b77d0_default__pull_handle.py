import math

import sand3d as s3d


def pull_handle_alone():
    b0 = pull_handle_body()
    return s3d.assembly("pull_handle_alone", b0)


def pull_handle_body():
    return s3d.group(
        "pull_handle_body",
        s3d.transform(pull_handle("pull_handle"), x=0, y=0, z=22.8, rx=0, ry=0, rz=0),
    )


def pull_handle(name, arch_d=44.45, t=6.35, bend_d=9.53, bottom_z=-18.98):
    radius = arch_d / 2
    bend = bend_d / 2
    spring = -bend
    corner = bottom_z + bend
    path = s3d.poly(
        [
            (-radius + bend, bottom_z),
            (radius - bend, bottom_z),
            s3d.arc(center=(radius - bend, corner), r=bend, start=270, end=360),
            (radius, spring),
            s3d.arc(center=(0, spring), r=radius, start=0, end=180),
            (-radius, corner),
            s3d.arc(center=(-radius + bend, corner), r=bend, start=180, end=270),
        ]
    )
    handle = s3d.wire(name, path, t, closed=True)
    return s3d.at(handle, rx=90)
