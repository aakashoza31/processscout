import math

import sand3d as s3d


def support_flange_alone():
    b0 = support_flange_body()
    return s3d.assembly("support_flange_alone", b0)


def support_flange_body():
    return s3d.group(
        "support_flange_body",
        s3d.transform(support_flange("support_flange"), x=0, y=0, z=31.75, rx=0, ry=0, rz=0),
    )


def support_flange(
    name,
    flange_d=228.6,
    thickness=26.16,
    upper_d=133.1,
    bore_d=114.76,
    hole_d=19.05,
    hole_radius=94.61,
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(flange_d), thickness, both=True), z=-18.67)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(upper_d), 37.34, both=True), z=13.08)
    s3d.join(plate, boss)
    s3d.hole(plate, hole_d, on=s3d.ring(8, hole_radius), depth=thickness)
    s3d.hole(plate, bore_d, depth=63.5)
    return plate
