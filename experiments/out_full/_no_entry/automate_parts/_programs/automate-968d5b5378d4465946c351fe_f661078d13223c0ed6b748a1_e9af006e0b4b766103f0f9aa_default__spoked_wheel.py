import math

import sand3d as s3d


def spoked_wheel_alone():
    b0 = spoked_wheel_body()
    return s3d.assembly("spoked_wheel_alone", b0)


def spoked_wheel_body():
    return s3d.group(
        "spoked_wheel_body",
        s3d.transform(spoked_wheel("spoked_wheel"), x=0, y=0, z=3.73, rx=0, ry=0, rz=0),
    )


def spoked_wheel(name, diameter=254, thickness=6.35, bore_d=3.2, window_r=63.5):
    radius = diameter / 2
    hub_r = 40
    inner_r = 84.665
    radial = inner_r - hub_r
    tangential = radial * 0.62
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    opening = s3d.extrude("opening", s3d.rect(radial, tangential), thickness + 2, both=True)
    opening = s3d.at(opening, x=(hub_r + inner_r) / 2)
    openings = s3d.at(opening, on=s3d.ring(5, 0))
    s3d.cut(plate, openings)
    s3d.hole(plate, bore_d)
    return plate
