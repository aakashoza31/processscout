import math

import sand3d as s3d


def side_rail_alone():
    b0 = side_rail_body()
    return s3d.assembly("side_rail_alone", b0)


def side_rail_body():
    return s3d.group(
        "side_rail_body",
        s3d.transform(side_rail("side_rail"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def side_rail(name, length=450.85, height=50.8, thick=4.76, bore_d=22.23):
    half = length / 2
    half_h = height / 2
    endcut = height * 0.45
    profile = s3d.poly(
        [
            (-half, -half_h + endcut),
            (-half, half_h),
            (half, half_h),
            (half, -half_h + endcut),
            (half - endcut, -half_h),
            (-half + endcut, -half_h),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, thick, both=True), rx=90, rz=90)
    frames = [
        s3d.Frame(origin=(2.38, -179.39, -9.52), normal=(-1, 0, 0)),
        s3d.Frame(origin=(2.38, 179.39, -9.52), normal=(-1, 0, 0)),
    ]
    s3d.hole(rail, bore_d, on=frames)
    return rail
