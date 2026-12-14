import math

import sand3d as s3d


def hinge_bracket_alone():
    b0 = hinge_bracket_body()
    return s3d.assembly("hinge_bracket_alone", b0)


def hinge_bracket_body():
    return s3d.group(
        "hinge_bracket_body",
        s3d.transform(hinge_bracket("hinge_bracket"), x=0, y=0, z=4.19, rx=0, ry=0, rz=0),
    )


def hinge_bracket(
    name,
    w=31.75,
    d=38.52,
    t=1.905,
    height=8.382,
    crown_d=10.29,
    shoulder_d=9.53,
    shoulder_y=7.85,
    shoulder_z=0.57,
    crown_z=-0.95,
    hole_d=6.35,
    hole_pitch=31.75,
):
    profile = bent_section(
        d, t, height, crown_d / 2, shoulder_d / 2, shoulder_y, shoulder_z, crown_z
    )
    part = s3d.extrude(name, profile, w, both=True, on=s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1)))
    return mounting_holes(part, hole_d, hole_pitch)


def bent_section(d, t, height, rc, rs, sy, sz, cz):
    a = math.degrees(math.atan2(sz - cz, sy))
    bottom = sz - rs
    top = bottom + t
    return s3d.poly(
        [
            (-d / 2, bottom),
            (-sy, bottom),
            s3d.arc(center=(-sy, sz), r=rs, start=270, end=360 - a),
            s3d.arc(center=(0, cz), r=rc - t, start=180 - a, end=a),
            s3d.arc(center=(sy, sz), r=rs, start=180 + a, end=270),
            (d / 2, bottom),
            (d / 2, top),
            (sy, top),
            s3d.arc(center=(sy, sz), r=rs - t, start=270, end=180 + a),
            s3d.arc(center=(0, cz), r=rc, start=a, end=180 - a),
            s3d.arc(center=(-sy, sz), r=rs - t, start=360 - a, end=270),
            (-d / 2, top),
        ]
    )


def mounting_holes(part, diameter, pitch):
    return s3d.hole(part, diameter, on=s3d.grid(1, 2, 0, pitch))
