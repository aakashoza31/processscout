import math

import sand3d as s3d


def pressure_washer_alone():
    b0 = pressure_washer_body()
    return s3d.assembly("pressure_washer_alone", b0)


def pressure_washer_body():
    return s3d.group(
        "pressure_washer_body",
        s3d.transform(pressure_washer("pressure_washer"), x=0, y=0, z=8.33, rx=0, ry=0, rz=0),
    )


def pressure_washer(
    name,
    outer_d=15.39,
    thickness=4,
    bore_d=5.5,
    rear_d=14,
    rear_land=0.81,
    groove_d=3,
    groove_offset=2.6,
    saddle_d=15,
    saddle_offset=8.2,
    rim_round=0.5,
    lip_round=0.3,
    draft_angle=1,
):
    back = -thickness / 2
    shoulder = back + rim_round + rear_land
    cone_start = thickness / 2 - (outer_d / 2 - (rear_d / 2 + rim_round + lip_round)) / math.tan(
        math.radians(draft_angle)
    )
    profile = s3d.poly(
        [
            (bore_d / 2, back),
            (rear_d / 2 - rim_round, back),
            s3d.tangent_arc((rear_d / 2, back + rim_round)),
            (rear_d / 2, shoulder),
            s3d.tangent_arc((rear_d / 2 + rim_round, shoulder + rim_round)),
            (outer_d / 2, thickness / 2),
            (bore_d / 2, thickness / 2),
        ]
    )
    washer = s3d.revolve(name, profile)
    washer = s3d.at(washer, rx=90)
    washer = s3d.transform(washer, mirror="y")
    washer = saddle(washer, saddle_d, saddle_offset, outer_d)
    washer = rear_groove(washer, groove_d, groove_offset)
    return washer


def saddle(ob, diameter, offset, span):
    tool = s3d.at(s3d.extrude("saddle", s3d.circle(diameter), span * 2, both=True), y=offset)
    return s3d.cut(ob, tool)


def rear_groove(ob, diameter, offset):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, -offset, 0), normal=(1, 0, 0)))
