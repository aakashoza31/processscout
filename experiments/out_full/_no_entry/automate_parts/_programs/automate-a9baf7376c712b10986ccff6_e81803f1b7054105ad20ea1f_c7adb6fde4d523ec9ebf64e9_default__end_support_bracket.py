import math

import sand3d as s3d


def end_support_bracket_alone():
    b0 = end_support_bracket_body()
    return s3d.assembly("end_support_bracket_alone", b0)


def end_support_bracket_body():
    return s3d.group(
        "end_support_bracket_body",
        s3d.transform(end_support_bracket("end_support_bracket"), x=0, y=0, z=14, rx=0, ry=0, rz=0),
    )


def end_support_bracket(
    name,
    width=30,
    length=128,
    height=28,
    window_pitch=100,
    window_size=20.3,
    lip=1.65,
    bore_d=5.3,
    wall=5.5,
    groove_d=4,
    groove_pitch=4.3,
    slot_pitch=8.3,
    slot_z=-7.04,
):
    body = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    end_window(body, width, window_pitch, window_size, lip)
    for side in ("+Z", "-Z"):
        s3d.hole(
            body, bore_d, depth=wall, on=s3d.grid(1, 2, py=window_pitch, on=s3d.bbox(body, side))
        )
    for side in ("+Y", "-Y"):
        s3d.hole(body, bore_d, depth=wall, on=s3d.bbox(body, side))
    top_groove(body, width, height, groove_d, groove_pitch)
    lower_slot(body, width, slot_pitch, groove_d, slot_z)
    return body


def end_window(body, width, pitch, size, lip):
    a = size / 2
    b = a - lip
    c = groove = 4.15
    d = c - lip
    profile = s3d.poly(
        [
            (-a, -a),
            (-c, -a),
            (-d, -b),
            (d, -b),
            (c, -a),
            (a, -a),
            (a, -c),
            (b, -d),
            (b, d),
            (a, c),
            (a, a),
            (c, a),
            (d, b),
            (-d, b),
            (-c, a),
            (-a, a),
            (-a, c),
            (-b, d),
            (-b, -d),
            (-a, -c),
        ]
    )
    tool = s3d.extrude("end window", profile, width, both=True)
    tool = s3d.at(tool, ry=90, on=s3d.grid(1, 2, py=pitch))
    s3d.cut(body, tool)


def top_groove(body, width, height, diameter, pitch):
    tool = s3d.extrude("top groove", s3d.slot(pitch + diameter, diameter), width, both=True)
    tool = s3d.at(tool, rx=90, rz=90, z=height / 2 - diameter / 2)
    s3d.cut(body, tool)
    tool = s3d.extrude("open groove", s3d.rect(pitch + diameter, diameter), width, both=True)
    s3d.cut(body, s3d.at(tool, rx=90, rz=90, z=height / 2))


def lower_slot(body, width, pitch, diameter, z):
    tool = s3d.extrude("lower slot", s3d.slot(pitch + diameter, diameter), width, both=True)
    s3d.cut(body, s3d.at(tool, rx=90, rz=90, z=z))
