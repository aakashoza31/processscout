import math

import sand3d as s3d


def steering_yoke_alone():
    b0 = steering_yoke_body()
    return s3d.assembly("steering_yoke_alone", b0)


def steering_yoke_body():
    return s3d.group(
        "steering_yoke_body",
        s3d.transform(steering_yoke("steering_yoke"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def steering_yoke(name, width=20, length=37, height=15, shaft_d=19.57):
    body_length = length - 12
    body_center = 3
    round_body = s3d.at(
        s3d.extrude("round_body", s3d.circle(shaft_d), body_length, both=True), rx=90, y=body_center
    )
    limit = s3d.at(
        s3d.extrude("limit", s3d.rect(width, height), body_length, both=True), rx=90, y=body_center
    )
    body = s3d.intersect(round_body, limit)
    end_pin = s3d.at(s3d.extrude("end_pin", s3d.circle(10), 3, both=True), rx=90, y=17)
    mid_pin = s3d.at(s3d.extrude("mid_pin", s3d.circle(6), 2, both=True), rx=90, y=-10.5)
    small_pin = s3d.at(s3d.extrude("small_pin", s3d.circle(2), 7, both=True), rx=90, y=-15)
    s3d.join(body, end_pin, mid_pin, small_pin)
    return body
