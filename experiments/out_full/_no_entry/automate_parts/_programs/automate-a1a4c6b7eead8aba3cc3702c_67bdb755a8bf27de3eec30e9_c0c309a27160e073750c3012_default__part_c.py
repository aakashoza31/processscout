import math

import sand3d as s3d


def part_c_alone():
    b0 = part_c_body()
    return s3d.assembly("part_c_alone", b0)


def part_c_body():
    return s3d.group(
        "part_c_body",
        s3d.transform(part_c("part_c"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def part_c(name, width=76.2, depth=25.4, height=38.1, bore_d=7.62, bore_depth=12.7):
    radius = width / 2
    base_z = -height / 2
    profile = s3d.poly(
        [
            (-radius, base_z),
            (radius, base_z),
            s3d.arc(center=(0, base_z), r=radius, start=0, end=180),
        ]
    )
    body = s3d.extrude(name, profile, depth, both=True)
    body = s3d.transform(body, rx=90)
    s3d.hole(
        body, bore_d, on=s3d.Frame((0, -depth / 2, -3.81), normal=(0, -1, 0)), depth=bore_depth
    )
    return body
