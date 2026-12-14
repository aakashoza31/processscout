import math

import sand3d as s3d


def nema_17_stepper_motor_alone():
    b0 = nema_17_stepper_motor_body()
    return s3d.assembly("nema_17_stepper_motor_alone", b0)


def nema_17_stepper_motor_body():
    return s3d.group(
        "nema_17_stepper_motor_body",
        s3d.transform(
            nema_17_stepper_motor("nema_17_stepper_motor"), x=0, y=0, z=36, rx=0, ry=0, rz=0
        ),
    )


def nema_17_stepper_motor(name, w=42.42, d=42.42, h=72, hole_d=3, shaft_d=5):
    corner = 7
    body_bottom = -h / 2 + 8.75
    body_top = 3.25
    body_h = body_top - body_bottom
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w, d, chamfer=corner), body_h, both=True),
        z=(body_top + body_bottom) / 2,
    )
    rear_h = 8.75
    rear = s3d.at(
        s3d.extrude("rear_cap", s3d.rect(w, d, chamfer=corner), rear_h, both=True),
        z=-h / 2 + rear_h / 2,
    )
    front_h = 8.75
    front = s3d.at(
        s3d.extrude("front_cap", s3d.rect(w, d, chamfer=corner), front_h, both=True),
        z=12 - front_h / 2,
    )
    s3d.hole(front, hole_d, depth=6, on=s3d.grid(2, 2, 31, 31).move(z=front_h / 2))
    hub = s3d.at(s3d.extrude("hub", s3d.circle(22), 2, both=True), z=13)
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), 22, both=True), z=25)
    s3d.join(body, rear, front, hub, shaft)
    return body
