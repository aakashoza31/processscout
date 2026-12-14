import math

import sand3d as s3d


def pivot_pin_alone():
    b0 = pivot_pin_body()
    return s3d.assembly("pivot_pin_alone", b0)


def pivot_pin_body():
    return s3d.group(
        "pivot_pin_body",
        s3d.transform(pivot_pin("pivot_pin"), x=0, y=0, z=7.58, rx=0, ry=0, rz=0),
    )


def pivot_pin(name, diameter=14, shaft_d=6, shaft_length=5, head_thickness=2, fillet_radius=2):
    shoulder = (shaft_length - head_thickness) / 2
    head = rounded_head(name, diameter, head_thickness, fillet_radius)
    head = s3d.at(head, rx=-90, y=shoulder)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True)
    shaft = s3d.at(shaft, rx=90, y=-head_thickness / 2)
    return s3d.join(head, shaft)


def rounded_head(name, diameter, thickness, radius):
    rim = diameter / 2
    profile = s3d.poly(
        [
            (0, 0),
            (rim, 0),
            s3d.arc(center=(rim - radius, thickness - radius), r=radius, start=0, end=90),
            (0, thickness),
        ]
    )
    return s3d.revolve(name, profile)
