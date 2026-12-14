import math

import sand3d as s3d


def lever_blade_alone():
    b0 = lever_blade_body()
    return s3d.assembly("lever_blade_alone", b0)


def lever_blade_body():
    return s3d.group(
        "lever_blade_body",
        s3d.transform(lever_blade("lever_blade"), x=0, y=0, z=28.93, rx=0, ry=0, rz=0),
    )


def lever_blade(
    name,
    width=120,
    thickness=5.9,
    height=57.85,
    heel=6,
    web=2,
    upper_r=22.5,
    lower_r=28.63,
    curve_d=400,
):
    bottom = -height / 2
    low = bottom + heel
    high = height / 2 - web
    joint_z = high - upper_r
    joint_x = width / 2 - 21.5 - upper_r
    lower_x = joint_x - lower_r
    profile = s3d.poly(
        [
            (-width / 2, bottom),
            (width / 2, bottom),
            (width / 2, high),
            (joint_x + upper_r, high),
            s3d.arc(center=(joint_x + upper_r, joint_z), r=upper_r, start=90, end=180),
            s3d.arc(center=(lower_x, joint_z), r=lower_r, start=0, end=-90),
            (-width / 2, joint_z - lower_r),
        ]
    )
    blade = s3d.at(s3d.extrude(name, profile, web, both=True), rx=90, y=(thickness - web) / 2)
    base = s3d.at(s3d.extrude("heel", s3d.rect(width, thickness), heel), z=bottom)
    base = curve_heel(base, curve_d, -3.11, -198.93)
    return s3d.join(blade, base)


def curve_heel(ob, diameter, x, y):
    return s3d.hole(ob, diameter, on=(x, y))
