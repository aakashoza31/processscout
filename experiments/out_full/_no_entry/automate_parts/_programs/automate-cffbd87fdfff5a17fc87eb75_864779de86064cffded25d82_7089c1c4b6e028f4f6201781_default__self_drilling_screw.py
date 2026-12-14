import math

import sand3d as s3d


def self_drilling_screw_alone():
    b0 = self_drilling_screw_body()
    return s3d.assembly("self_drilling_screw_alone", b0)


def self_drilling_screw_body():
    return s3d.group(
        "self_drilling_screw_body",
        s3d.transform(
            self_drilling_screw("self_drilling_screw"), x=0, y=0, z=27.54, rx=0, ry=0, rz=0
        ),
    )


def self_drilling_screw(name, shaft_d=3.06, flange_d=10.52, length=55.08):
    core = s3d.extrude(name, s3d.circle(shaft_d), length, both=True)
    flange = s3d.at(s3d.cylinder("flange", flange_d, 0.76), z=23.99)
    hex_head = s3d.at(s3d.extrude("hex_head", s3d.polygon(6, 7.18), 3.04), z=24.50)
    threaded = s3d.at(s3d.thread("thread", 4.83, 47.0, 1.6), z=-23.5)
    point = s3d.at(s3d.cone("point", 0, 3.06, d2=shaft_d), z=-27.54)
    s3d.join(core, flange, hex_head, threaded, point)
    return core
