import math

import sand3d as s3d


def lower_pivot_cheek_alone():
    b0 = lower_pivot_cheek_body()
    return s3d.assembly("lower_pivot_cheek_alone", b0)


def lower_pivot_cheek_body():
    return s3d.group(
        "lower_pivot_cheek_body",
        s3d.transform(lower_pivot_cheek("lower_pivot_cheek"), x=0, y=0, z=28.46, rx=0, ry=0, rz=0),
    )


def lower_pivot_cheek(
    name,
    thickness=5,
    width=90.79,
    height=56.92,
    pivot_y=-35.4,
    pivot_z=13.7,
    heel_y=-25.74,
    heel_z=-18.46,
    corner_d=20,
    sweep_d=138.69,
    bore_d=6,
    crown_y=-14,
    lip_depth=4,
    lip_width=6.5,
):
    outline = cheek_outline(
        width,
        height,
        pivot_y,
        pivot_z,
        heel_y,
        heel_z,
        corner_d / 2,
        sweep_d / 2,
        crown_y,
        lip_depth,
        lip_width,
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = s3d.at(plate, rx=90, rz=90)
    return pivot_bore(plate, thickness, pivot_y, pivot_z, bore_d)


def cheek_outline(
    width, height, py, pz, hy, hz, radius, sweep_radius, crown_y, lip_depth, lip_width
):
    top_end = height / 2 - lip_depth
    return s3d.poly(
        [
            (crown_y, height / 2),
            s3d.arc(center=(py, pz), r=radius, start=100, end=195),
            s3d.arc(center=(hy, hz), r=radius, start=195, end=268),
            s3d.arc(center=(py, pz), r=sweep_radius, start=-35, end=-15),
            (width / 2 - lip_width, top_end - lip_depth + 0.5),
            (width / 2 - 0.5, top_end - lip_depth),
            (width / 2, top_end),
        ]
    )


def pivot_bore(plate, thickness, y, z, diameter):
    return s3d.hole(plate, diameter, on=s3d.Frame(origin=(thickness / 2, y, z), normal=(1, 0, 0)))
