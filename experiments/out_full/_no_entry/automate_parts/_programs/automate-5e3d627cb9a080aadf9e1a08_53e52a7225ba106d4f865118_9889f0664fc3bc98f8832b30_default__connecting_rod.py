import math

import sand3d as s3d


def connecting_rod_alone():
    b0 = connecting_rod_body()
    return s3d.assembly("connecting_rod_alone", b0)


def connecting_rod_body():
    return s3d.group(
        "connecting_rod_body",
        s3d.transform(connecting_rod("connecting_rod"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def connecting_rod(name, length=158.75, thickness=19.05, height=31.75, bore_d=19.05):
    end_spacing = length - height
    profile = s3d.slot(length, height)
    rod = s3d.at(s3d.extrude(name, profile, thickness, both=True), rx=90)
    s3d.hole(rod, bore_d, on=s3d.grid(2, 1, end_spacing, 0).turn(rx=90))
    return rod
