import math

import sand3d as s3d


def universal_joint_ball_alone():
    b0 = universal_joint_ball_body()
    return s3d.assembly("universal_joint_ball_alone", b0)


def universal_joint_ball_body():
    return s3d.group(
        "universal_joint_ball_body",
        s3d.transform(
            universal_joint_ball("universal_joint_ball"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0
        ),
    )


def universal_joint_ball(
    name,
    diameter=10.58,
    outer_diameter=12.7,
    shaft_diameter=2.54,
    shaft_length=1.08,
    shaft_radius=5.68,
):
    ball = s3d.at(s3d.sphere(name, diameter), z=-diameter / 2)
    pins = radial_pins(outer_diameter, shaft_diameter, shaft_radius - shaft_length / 2)
    return s3d.join(ball, pins)


def radial_pins(envelope_d, pin_d, root):
    pin = s3d.at(s3d.cylinder("pin", pin_d, envelope_d / 2 - root), ry=90, x=root)
    pins = s3d.at(pin, on=s3d.ring(4, 0))
    joined = s3d.join(pins[0], pins[1:])
    envelope = s3d.at(s3d.sphere("envelope", envelope_d), z=-envelope_d / 2)
    joined = s3d.intersect(joined, envelope)
    return s3d.transform(joined, ry=90)
