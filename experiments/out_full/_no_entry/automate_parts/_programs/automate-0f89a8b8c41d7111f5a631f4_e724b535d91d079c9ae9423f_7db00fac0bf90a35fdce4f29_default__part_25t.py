import math

import sand3d as s3d


def part_25t_alone():
    b0 = part_25t_body()
    return s3d.assembly("part_25t_alone", b0)


def part_25t_body():
    return s3d.group(
        "part_25t_body",
        s3d.transform(part_25t("part_25t"), x=0, y=0, z=8, rx=0, ry=0, rz=0),
    )


def part_25t(name, bore_d=4, base_d=20.15, base_h=10, top_d=14, top_h=6):
    base = s3d.at(s3d.extrude(name, s3d.circle(base_d), base_h, both=True), z=-3)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(top_d), top_h, both=True), z=5)
    body = s3d.join(base, boss)
    s3d.hole(body, bore_d)
    return body
