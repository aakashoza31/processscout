import math

import sand3d as s3d


def trestle_leg_alone():
    b0 = trestle_leg_body()
    return s3d.assembly("trestle_leg_alone", b0)


def trestle_leg_body():
    return s3d.group(
        "trestle_leg_body",
        s3d.transform(trestle_leg("trestle_leg"), x=0, y=0, z=609.6, rx=0, ry=0, rz=0),
    )


def trestle_leg(name, w=101.6, d=50.8, h=1219.2, bore_d=25.4, bore_z=558.8):
    slope = w * 0.17 / 2
    profile = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2 + slope), (w / 2, h / 2), (-w / 2, h / 2)])
    leg = s3d.extrude(name, profile, d, both=True)
    leg = s3d.at(leg, rx=90)
    s3d.hole(leg, bore_d, on=s3d.Frame((0, 0, bore_z), normal=(0, 1, 0)))
    return leg
