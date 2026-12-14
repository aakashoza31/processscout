import math

import sand3d as s3d


def outer_race_alone():
    b0 = outer_race_body()
    return s3d.assembly("outer_race_alone", b0)


def outer_race_body():
    return s3d.group(
        "outer_race_body",
        s3d.transform(outer_race("outer_race"), x=0, y=0, z=250, rx=0, ry=0, rz=0),
    )


def outer_race(
    name, w=1000, d=400, h=500, bore_d=900, relief_d=783.55, relief_x=139.05, relief_z=402.33
):
    outline = s3d.poly(
        [(-w / 2, 0), s3d.arc(center=(0, 0), r=w / 2, start=180, end=360), (-w / 2, 0)]
    )
    race = s3d.extrude(name, outline, d, both=True)
    race = race_bores(race, d, bore_d, relief_d, relief_x, relief_z - h / 2)
    return s3d.at(race, rx=90, z=h / 2)


def race_bores(race, depth, bore_d, relief_d, relief_x, relief_y):
    race = s3d.hole(race, bore_d)
    relief_frame = s3d.Frame((0, relief_y, depth / 2))
    return s3d.hole(race, relief_d, on=s3d.grid(2, 1, 2 * relief_x, on=relief_frame))
