import math

import sand3d as s3d


def mounting_stud_alone():
    b0 = mounting_stud_body()
    return s3d.assembly("mounting_stud_alone", b0)


def mounting_stud_body():
    return s3d.group(
        "mounting_stud_body",
        s3d.transform(mounting_stud("mounting_stud"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def mounting_stud(
    name, shaft_d=3, shaft_l=3.2, collar_d=3.88, collar_l=1, head_d=5, head_l=2, crown_r=2.05
):
    total = head_l + shaft_l + collar_l
    shoulder = -total / 2 + head_l
    shaft = s3d.at(
        s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), rx=90, y=shoulder + shaft_l / 2
    )
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True),
        rx=90,
        y=total / 2 - collar_l / 2,
    )
    head = crown("head", head_d, head_l, crown_r)
    head = s3d.at(head, rx=-90, y=-total / 2)
    return s3d.join(shaft, collar, head)


def crown(name, diameter, length, radius):
    centre_z = radius
    end_angle = math.degrees(math.asin((length - centre_z) / radius))
    centre_r = diameter / 2 - math.sqrt(radius**2 - (length - centre_z) ** 2)
    outline = s3d.poly(
        [
            (0, 0),
            (centre_r, 0),
            s3d.arc(center=(centre_r, centre_z), r=radius, start=-90, end=end_angle),
            (0, length),
        ]
    )
    return s3d.revolve(name, outline)
