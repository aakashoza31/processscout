import math

import sand3d as s3d


def folding_leg_alone():
    b0 = folding_leg_body()
    return s3d.assembly("folding_leg_alone", b0)


def folding_leg_body():
    return s3d.group(
        "folding_leg_body",
        s3d.transform(folding_leg("folding_leg"), x=0, y=0, z=41.02, rx=0, ry=0, rz=0),
    )


def folding_leg(
    name,
    length=274.21,
    thickness=19.05,
    height=82.03,
    end_radius=19.05,
    crown_x=82.86,
    crown_z=21.97,
    nose_x=116.93,
    nose_z=11.58,
    lower_x=118.05,
    lower_z=5.68,
    heel_x=115.83,
    heel_z=2.4,
    large_x=-111.89,
    large_z=-17.78,
    small_x=109.68,
    small_z=8.97,
):
    outline = s3d.poly(
        [
            (-length / 2, -height / 2),
            (-length / 2, 0),
            s3d.arc(center=(crown_x, crown_z), r=end_radius, start=100, end=70),
            s3d.arc(center=(nose_x, nose_z), r=end_radius, start=70, end=0),
            s3d.arc(center=(lower_x, lower_z), r=end_radius, start=0, end=-60),
            s3d.arc(center=(heel_x, heel_z), r=end_radius, start=-60, end=-80),
            (crown_x, -height / 2 + thickness),
            (-length / 2, -height / 2),
        ]
    )
    leg = s3d.at(s3d.extrude(name, outline, thickness, both=True), rx=90)
    leg = leg_bore(leg, thickness, large_x, large_z, thickness)
    leg = leg_bore(leg, thickness / 3, small_x, small_z, thickness)
    return leg


def leg_bore(ob, diameter, x, z, thickness):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, -thickness / 2, z), normal=(0, -1, 0)))
