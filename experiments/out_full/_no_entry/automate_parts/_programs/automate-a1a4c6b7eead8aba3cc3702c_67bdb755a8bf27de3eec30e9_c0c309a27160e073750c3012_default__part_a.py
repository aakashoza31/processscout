import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=19.05, rx=0, ry=0, rz=0),
    )


def part_a(name, w=76.2, d=25.4, h=38.1, bore_d=7.62):
    r = w / 2
    outline = s3d.poly([(-r, 0), s3d.arc(center=(0, 0), r=r, start=0, end=180), (-r, 0)])
    body = s3d.extrude(name, outline, d, both=True)
    body = s3d.transform(body, z=-h / 2, rx=90)
    s3d.hole(body, bore_d, on=s3d.bbox(body, "+Y").move(y=-3.81), depth=d / 2)
    return body
