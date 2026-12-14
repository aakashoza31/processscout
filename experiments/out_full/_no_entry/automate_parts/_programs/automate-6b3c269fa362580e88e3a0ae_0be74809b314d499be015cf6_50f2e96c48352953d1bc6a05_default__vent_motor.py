import math

import sand3d as s3d


def vent_motor_alone():
    b0 = vent_motor_body()
    return s3d.assembly("vent_motor_alone", b0)


def vent_motor_body():
    return s3d.group(
        "vent_motor_body",
        s3d.transform(vent_motor("vent_motor"), x=0, y=0, z=6, rx=0, ry=0, rz=0),
    )


def vent_motor(name, width=10, length=35.6, height=12):
    housing_length = 9
    housing = s3d.at(
        s3d.extrude("housing", s3d.rect(width, housing_length), height, both=True), y=-3.3
    )
    round_body = s3d.at(
        s3d.extrude("round_body", s3d.circle(height), 15.1, both=True), y=8.75, rx=90
    )
    limit = s3d.at(s3d.extrude("limit", s3d.rect(width, 15.1), height, both=True), y=8.75)
    motor = s3d.intersect(round_body, limit)
    rear_shaft = s3d.at(s3d.extrude("rear_shaft", s3d.circle(3), 10, both=True), y=-12.8, rx=90)
    front_shaft = s3d.at(s3d.extrude("front_shaft", s3d.circle(5), 1.5, both=True), y=17.05, rx=90)
    s3d.join(housing, motor, rear_shaft, front_shaft)
    return housing
