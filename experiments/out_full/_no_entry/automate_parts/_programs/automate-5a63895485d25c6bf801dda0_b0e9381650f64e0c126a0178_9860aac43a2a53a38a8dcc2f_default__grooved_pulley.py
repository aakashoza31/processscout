import math

import sand3d as s3d


def grooved_pulley_alone():
    b0 = grooved_pulley_body()
    return s3d.assembly("grooved_pulley_alone", b0)


def grooved_pulley_body():
    return s3d.group(
        "grooved_pulley_body",
        s3d.transform(grooved_pulley("grooved_pulley"), x=0, y=0, z=111.27, rx=0, ry=0, rz=0),
    )


def grooved_pulley(name, d=251.31, bore_d=101.6, h=222.54, hub_d=203.2, hub_h=177.8):
    base = s3d.at(s3d.cylinder(name, hub_d, hub_h), z=-h / 2)
    s3d.hole(base, bore_d)
    flight = screw_flight(d, hub_d, hub_h, h - hub_h, bore_d / 4)
    return s3d.join(base, s3d.at(flight, z=-h / 2))


def screw_flight(d, root_d, length, pitch, overhang):
    overlap = (d - root_d) / 100
    profile = s3d.poly([(overlap, 0), (-(d - root_d) / 2, pitch), (overhang, pitch)])
    return s3d.sweep("flight", profile, s3d.helix(root_d, length / 4, length), frenet=True)
