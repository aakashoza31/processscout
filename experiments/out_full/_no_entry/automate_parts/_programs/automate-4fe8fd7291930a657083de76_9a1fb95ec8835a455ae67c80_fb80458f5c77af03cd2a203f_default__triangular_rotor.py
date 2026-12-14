import math

import sand3d as s3d


def triangular_rotor_alone():
    b0 = triangular_rotor_body()
    return s3d.assembly("triangular_rotor_alone", b0)


def triangular_rotor_body():
    return s3d.group(
        "triangular_rotor_body",
        s3d.transform(triangular_rotor("triangular_rotor"), x=0, y=0, z=3.5, rx=0, ry=0, rz=0),
    )


def triangular_rotor(name, w=76.21, h=66.01, t=7, bore_d=22):
    plate = s3d.extrude(
        name, s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (0, h / 2)]), t, both=True
    )
    s3d.hole(plate, bore_d, on=(0, -11))
    score_lines(plate, w, h, t)
    return plate


def score_lines(plate, w, h, t):
    half = w / 4
    lower = -h / 2
    mid = 0
    length = (half * half + (h / 2) * (h / 2)) ** 0.5
    depth = t / 10
    width = t / 12
    horizontal = s3d.at(
        s3d.extrude("score", s3d.rect(w / 2, width), depth), y=mid, z=t / 2 - depth / 2
    )
    left = s3d.at(
        s3d.extrude("score", s3d.rect(length, width), depth),
        x=-half / 2,
        y=lower / 2,
        z=t / 2 - depth / 2,
        rz=-60,
    )
    right = s3d.at(
        s3d.extrude("score", s3d.rect(length, width), depth),
        x=half / 2,
        y=lower / 2,
        z=t / 2 - depth / 2,
        rz=60,
    )
    s3d.cut(plate, horizontal, left, right)
