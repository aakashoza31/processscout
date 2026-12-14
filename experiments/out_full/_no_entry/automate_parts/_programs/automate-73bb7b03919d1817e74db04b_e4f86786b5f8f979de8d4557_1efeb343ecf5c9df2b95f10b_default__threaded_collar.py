import math

import sand3d as s3d


def threaded_collar_alone():
    b0 = threaded_collar_body()
    return s3d.assembly("threaded_collar_alone", b0)


def threaded_collar_body():
    return s3d.group(
        "threaded_collar_body",
        s3d.transform(threaded_collar("threaded_collar"), x=0, y=0, z=1.12, rx=0, ry=0, rz=0),
    )


def threaded_collar(name, length=4.25, major_d=2.24, shaft_d=2.05, band_length=1.5, band_y=0.62):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), length, both=True), rx=90)
    band = s3d.at(
        s3d.extrude(name + "_band", s3d.circle(major_d), band_length, both=True), rx=90, y=band_y
    )
    s3d.join(shaft, band)
    return shaft
