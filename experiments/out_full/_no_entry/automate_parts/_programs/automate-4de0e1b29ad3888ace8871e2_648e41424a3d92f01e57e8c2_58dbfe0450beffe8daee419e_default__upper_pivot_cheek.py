import math

import sand3d as s3d


def upper_pivot_cheek_alone():
    b0 = upper_pivot_cheek_body()
    return s3d.assembly("upper_pivot_cheek_alone", b0)


def upper_pivot_cheek_body():
    return s3d.group(
        "upper_pivot_cheek_body",
        s3d.transform(upper_pivot_cheek("upper_pivot_cheek"), x=0, y=0, z=28.46, rx=0, ry=0, rz=0),
    )


def upper_pivot_cheek(
    name,
    thickness=5,
    width=90.79,
    height=56.92,
    pivot_y=-35.4,
    pivot_z=13.7,
    heel_y=-25.74,
    heel_z=-18.46,
    corner_radius=10,
    sweep_d=138.69,
    bore_d=6,
):
    profile = cheek_outline(
        width, height, pivot_y, pivot_z, heel_y, heel_z, corner_radius, sweep_d / 2
    )
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = pivot_bore(plate, bore_d, pivot_y, pivot_z)
    return s3d.at(plate, rx=90, rz=90)


def cheek_outline(width, height, py, pz, hy, hz, radius, sweep_radius):
    return s3d.poly(
        [
            (-height / 4, height / 2),
            s3d.arc(center=(py, pz), r=radius, start=102, end=195),
            s3d.arc(center=(hy, hz), r=radius, start=195, end=272),
            s3d.arc(center=(py, pz), r=sweep_radius, start=-35, end=-5),
            (width / 2 - 6.5, height / 2 - 8),
            (width / 2, height / 2 - 8.5),
            (width / 2, height / 2 - 4.5),
        ]
    )


def pivot_bore(plate, diameter, y, z):
    return s3d.hole(plate, diameter, on=(y, z))
