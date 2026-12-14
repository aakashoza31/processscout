import math

import sand3d as s3d


def flanged_housing_alone():
    b0 = flanged_housing_body()
    return s3d.assembly("flanged_housing_alone", b0)


def flanged_housing_body():
    return s3d.group(
        "flanged_housing_body",
        s3d.transform(flanged_housing("flanged_housing"), x=0, y=0, z=13.62, rx=0, ry=0, rz=0),
    )


def flanged_housing(name, width=66, height=66, total_h=27.25):
    flange_t = 1.5
    outer_d = 43
    flange_z = -total_h / 2 + flange_t / 2
    boss_h = total_h - flange_t
    flange = s3d.at(s3d.extrude(name, s3d.circle(width), flange_t, both=True), z=flange_z)
    boss = s3d.at(s3d.cylinder("boss", outer_d, boss_h), z=-total_h / 2 + flange_t)
    part = s3d.join(flange, boss)
    s3d.hole(part, 32.8, on=s3d.bbox(part, "+Z"))
    s3d.hole(
        part,
        3,
        depth=5.75,
        on=[(-16.67, -9.62, total_h / 2), (16.67, -9.62, total_h / 2), (0, 19.25, total_h / 2)],
    )
    return part
