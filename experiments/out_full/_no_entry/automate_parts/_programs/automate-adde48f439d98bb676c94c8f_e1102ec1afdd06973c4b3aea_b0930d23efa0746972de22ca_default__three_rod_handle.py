import math

import sand3d as s3d


def three_rod_handle_alone():
    b0 = three_rod_handle_body()
    return s3d.assembly("three_rod_handle_alone", b0)


def three_rod_handle_body():
    return s3d.group(
        "three_rod_handle_body",
        s3d.transform(three_rod_handle("three_rod_handle"), x=0, y=0, z=4.18, rx=0, ry=0, rz=0),
    )


def three_rod_handle(
    name,
    width=100.01,
    length=148.01,
    height=8.36,
    bar_depth=8,
    corner=2,
    rod_d=4.05,
    pitch=44.38,
    rod_length=100,
    grip_d=8.6,
    grip_length=42,
    groove_width=5.1,
    groove_floor=0.76,
):
    mid_z = 0.12
    bar_y = -30
    bar_height = 8.1
    bar = s3d.extrude(name, s3d.rect(bar_height, bar_depth, r=corner), width, both=True)
    bar = s3d.at(bar, ry=90, y=bar_y, z=mid_z)
    rods = make_rods(rod_d, rod_length, pitch, length / 2 - rod_length / 2, mid_z)
    grip = make_grip(
        grip_d, grip_length, groove_width, groove_floor, -length / 2 + grip_length / 2, mid_z
    )
    return s3d.join(bar, rods, grip)


def make_rods(d, length, pitch, y, z):
    rods = s3d.extrude("rods", s3d.circle(d), length, both=True)
    return s3d.at(rods, on=s3d.grid(3, 1, pitch), rx=90, y=y, z=z)


def make_grip(d, length, groove_width, floor, y, z):
    grip = s3d.at(s3d.extrude("grip", s3d.circle(d), length, both=True), rx=90, y=y, z=z)
    tool = s3d.at(s3d.box("groove", groove_width, length, d), y=y, z=floor)
    return s3d.cut(grip, tool)
