import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def part_b(name, width=17.01, depth=15.02, height=8, bore_d=10):
    x = width / 2
    y = depth / 2
    flat = x / 2
    profile = s3d.poly(
        [(flat, y), (-flat, y), (-x, 0), (-flat, -y), (flat, -y), (x, 0)], fillet=0.8
    )
    body = s3d.extrude(name, profile, height, both=True)
    s3d.hole(body, bore_d)
    s3d.fillet(body, 1.2, edges="top bottom")
    return body
