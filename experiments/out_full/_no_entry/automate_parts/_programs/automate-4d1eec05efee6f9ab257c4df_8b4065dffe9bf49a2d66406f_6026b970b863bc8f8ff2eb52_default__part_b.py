import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=39.94, rx=0, ry=0, rz=0),
    )


def part_b(name, w=57.76, d=50.02, h=79.87, lug=9.8):
    bottom = -h / 2
    base = bottom + lug
    body = hex_band(name, base, -18, w / 2, 28)
    for z0, z1, r0, r1 in [
        (-18, -10, 28, 26),
        (-10, 0, 26, 21),
        (0, 10, 21, 18.2),
        (10, 20, 18.2, 17.5),
        (20, 30, 17.5, 10),
        (30, 35, 10, 8.5),
        (35, 38, 8.5, 7),
        (38, h / 2, 7, 4.5),
    ]:
        s3d.join(body, hex_band("shoulder", z0, z1, r0, r1))
    stem = s3d.at(s3d.extrude("lug", s3d.rect(lug, lug), lug), z=bottom)
    return s3d.join(body, stem)


def hex_band(name, z0, z1, r0, r1):
    angle = math.degrees(math.atan((r0 - r1) * math.sqrt(3) / 2 / (z1 - z0)))
    return s3d.at(s3d.extrude(name, s3d.polygon(6, 2 * r0), z1 - z0, taper=angle), z=z0)
