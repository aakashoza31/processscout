import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=1051.25, rx=0, ry=0, rz=0),
    )


def part_a(name, width=1065, depth=220, height=2102.5, flange=100, wall=10):
    front = portal_flange(name, width, height, flange, wall, height / 2)
    front = s3d.at(front, y=(depth - wall) / 2)
    rear = s3d.transform(s3d.copy(front), mirror="y")
    web = portal_flange(
        "web",
        width - 2 * (flange - wall),
        height,
        wall,
        depth - 2 * wall,
        height / 2 - flange + wall,
    )
    return s3d.join(front, rear, web)


def portal_flange(name, width, height, band, thickness, top):
    half = width / 2
    bottom = -height / 2
    outline = s3d.poly(
        [
            (-half, bottom),
            (-half, top),
            (half, top),
            (half, bottom),
            (half - band, bottom),
            (half - band, top - band),
            (-half + band, top - band),
            (-half + band, bottom),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
