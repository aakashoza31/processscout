import math

import sand3d as s3d


def clamp_screw_alone():
    b0 = clamp_screw_body()
    return s3d.assembly("clamp_screw_alone", b0)


def clamp_screw_body():
    return s3d.group(
        "clamp_screw_body",
        s3d.transform(clamp_screw("clamp_screw"), x=0, y=0, z=14.5, rx=0, ry=0, rz=0),
    )


def clamp_screw(name, base_d=22, lobe_d=3.46, shaft_d=10, shaft_l=21, tip_d=8):
    foot_z = -(shaft_l / 2 + 2)
    foot = s3d.at(s3d.extrude("foot", s3d.circle(base_d), 4, both=True), z=foot_z)
    lobes = s3d.at(s3d.cylinder("lobe", lobe_d, 4), z=foot_z - 2)
    lobes = s3d.at(lobes, on=s3d.ring(8, base_d / 2))
    shaft = s3d.at(s3d.thread("threaded_shaft", shaft_d, shaft_l, 2.2), z=-shaft_l / 2)
    core = s3d.at(s3d.cylinder("core", shaft_d - 2, shaft_l), z=-shaft_l / 2)
    tip = s3d.at(s3d.sphere("tip", tip_d), z=shaft_l / 2 - tip_d / 2)
    s3d.join(foot, lobes, shaft, core, tip)
    return foot
