import math

import sand3d as s3d


def part_e_alone():
    b0 = part_e_body()
    return s3d.assembly("part_e_alone", b0)


def part_e_body():
    return s3d.group(
        "part_e_body",
        s3d.transform(part_e("part_e"), x=0, y=0, z=6.03, rx=0, ry=0, rz=0),
    )


def part_e(
    name, thickness=5, root_d=10, bore_d=3, teeth=10, tip_radius=6.05, corner_r=0.5, phase=12
):
    wheel = s3d.extrude(name, s3d.circle(root_d), thickness, both=True)
    wheel = add_teeth(wheel, thickness, root_d / 2, tip_radius, corner_r, teeth, phase)
    wheel = s3d.hole(wheel, bore_d)
    return s3d.at(wheel, ry=90)


def add_teeth(wheel, thickness, root_r, tip_r, corner_r, count, phase):
    profile = s3d.poly(
        [
            (root_r - corner_r, -2.5 * corner_r),
            (tip_r, -1.5 * corner_r),
            (tip_r, 1.5 * corner_r),
            (root_r - corner_r, 2.5 * corner_r),
        ],
        fillet=corner_r,
    )
    tooth = s3d.extrude("tooth", profile, thickness, both=True)
    teeth = s3d.at(tooth, on=s3d.ring(count, 0, start=phase))
    return s3d.join(wheel, teeth)
