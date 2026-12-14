import math

import sand3d as s3d


def gt2_pulley_alone():
    b0 = gt2_pulley_body()
    return s3d.assembly("gt2_pulley_alone", b0)


def gt2_pulley_body():
    return s3d.group(
        "gt2_pulley_body",
        s3d.transform(gt2_pulley("gt2_pulley"), x=0, y=0, z=8.25, rx=0, ry=0, rz=0),
    )


def gt2_pulley(
    name,
    d=16,
    h=16.5,
    flange_t=1.5,
    belt_h=7.5,
    belt_d=12,
    bore_d=5,
    groove_d=1.11,
    groove_radius=5.81,
    screw_d=3,
):
    bottom = -h / 2
    shoulder = bottom + flange_t + belt_h
    body = s3d.at(s3d.extrude(name, s3d.circle(d), flange_t), z=bottom)
    belt = s3d.at(s3d.extrude("belt", s3d.circle(belt_d), belt_h), z=bottom + flange_t)
    belt = belt_grooves(belt, groove_d, groove_radius, belt_h)
    hub = s3d.at(s3d.extrude("hub", s3d.circle(d), h / 2 - shoulder), z=shoulder)
    body = s3d.join(body, belt, hub)
    body = s3d.hole(body, bore_d)
    return screw_bore(body, screw_d, h / 2 - screw_d)


def belt_grooves(ob, diameter, radius, depth):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.ring(20, radius, on=ob.face("top")))


def screw_bore(ob, diameter, height):
    return s3d.hole(ob, diameter, depth=6, on=s3d.bbox(ob, "-X").move(y=height))
