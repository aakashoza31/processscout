import math

import sand3d as s3d


def universal_joint_yoke_alone():
    b0 = universal_joint_yoke_body()
    return s3d.assembly("universal_joint_yoke_alone", b0)


def universal_joint_yoke_body():
    return s3d.group(
        "universal_joint_yoke_body",
        s3d.transform(
            universal_joint_yoke("universal_joint_yoke"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def universal_joint_yoke(
    name,
    length=22.23,
    diameter=12.7,
    bore=6.34,
    fork_bore=10.58,
    pin=2.54,
    ear_radius=3.175,
    shoulder=0.065,
    pin_x=7.94,
    root_x=3.24,
    bevel=0.635,
    cross_x=-7.3,
    cross_d=1.57,
    oil_d=2.12,
):
    body = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    body = s3d.at(body, ry=90)
    s3d.chamfer(body, bevel, edges="bottom")
    axial_bores(body, length, shoulder, bore, fork_bore)
    fork_envelope(body, length, diameter, ear_radius, root_x, pin_x, shoulder)
    s3d.hole(body, pin, on=s3d.Frame((pin_x, -diameter / 2, 0), (0, -1, 0)))
    s3d.hole(body, cross_d, on=s3d.Frame((cross_x, diameter / 2, 0), (0, 1, 0)), depth=diameter / 2)
    s3d.hole(body, oil_d, on=s3d.Frame((cross_x, 0, diameter / 2)), depth=1.59)
    return body


def axial_bores(body, length, shoulder, bore, fork_bore):
    s3d.hole(body, bore, on=s3d.Frame((-length / 2, 0, 0), (-1, 0, 0)))
    s3d.hole(
        body, fork_bore, on=s3d.Frame((length / 2, 0, 0), (1, 0, 0)), depth=length / 2 - shoulder
    )


def fork_envelope(body, length, diameter, radius, root_x, pin_x, shoulder):
    outline = s3d.poly(
        [
            (-length / 2, -diameter / 2),
            (-length / 2, diameter / 2),
            (shoulder, diameter / 2),
            s3d.arc(center=(root_x, diameter / 2), r=radius, start=180, end=270),
            (pin_x, radius),
            s3d.arc(center=(pin_x, 0), r=radius, start=90, end=-90),
            (root_x, -radius),
            s3d.arc(center=(root_x, -diameter / 2), r=radius, start=90, end=180),
        ]
    )
    envelope = s3d.extrude("fork envelope", outline, diameter, both=True)
    envelope = s3d.at(envelope, rx=90)
    s3d.intersect(body, envelope)
