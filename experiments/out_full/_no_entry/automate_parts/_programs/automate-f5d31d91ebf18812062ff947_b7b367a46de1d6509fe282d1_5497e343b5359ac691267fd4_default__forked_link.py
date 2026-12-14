import math

import sand3d as s3d


def forked_link_alone():
    b0 = forked_link_body()
    return s3d.assembly("forked_link_alone", b0)


def forked_link_body():
    return s3d.group(
        "forked_link_body",
        s3d.transform(forked_link("forked_link"), x=0, y=0, z=54.12, rx=0, ry=0, rz=0),
    )


def forked_link(
    name,
    length=670.92,
    width=100,
    height=100,
    shaft_d=50,
    bore_d=15,
    collar_x=-35.46,
    fork_root=250,
    tine_length=50,
    fork_t=40,
):
    end = length / 2
    rod = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), fork_root + end, both=True),
        ry=90,
        x=(fork_root - end) / 2,
    )
    collar = rounded_collar(height, width - fork_t / 2, shaft_d / 2, collar_x)
    fork = fork_outline(end, fork_root, width, tine_length, fork_t)
    part = s3d.join(rod, collar, fork)
    return axial_bore(part, bore_d)


def rounded_collar(diameter, length, radius, x):
    collar = s3d.extrude("collar", s3d.circle(diameter), length, both=True)
    collar = s3d.fillet(collar, radius, edges="top bottom")
    return s3d.at(collar, rx=90, x=x)


def fork_outline(end, root, width, tine_length, thickness):
    r = thickness / 4
    back = end - tine_length
    profile = s3d.poly(
        [
            (root, -width / 4),
            (back, -width / 2),
            (end, -width / 2),
            (end, -width / 2 + 2 * r),
            (back, -width / 2 + 2 * r),
            (back, -width / 2 + 3 * r),
            (back, width / 2 - 3 * r),
            (back, width / 2 - 2 * r),
            (end, width / 2 - 2 * r),
            (end, width / 2),
            (back, width / 2),
            (root, width / 4),
        ],
        fillet=r,
    )
    return s3d.extrude("fork", profile, thickness, both=True)


def axial_bore(part, diameter):
    return s3d.hole(part, diameter, on=s3d.bbox(part, "-X"))
