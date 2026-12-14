import math

import sand3d as s3d


def link_plate_alone():
    b0 = link_plate_body()
    return s3d.assembly("link_plate_alone", b0)


def link_plate_body():
    return s3d.group(
        "link_plate_body",
        s3d.transform(link_plate("link_plate"), x=0, y=0, z=21.25, rx=0, ry=0, rz=0),
    )


def link_plate(name, thickness=3.175, width=20, length=42.5, upper_d=13, hole_d=3.85, pitch=26):
    lower_r = width / 2
    upper_r = upper_d / 2
    lower_z = -length / 2 + lower_r
    upper_z = lower_z + pitch
    tangent_angle = math.degrees(math.asin((lower_r - upper_r) / pitch))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, upper_z), r=upper_r, start=tangent_angle, end=180 - tangent_angle),
            s3d.arc(
                center=(0, lower_z), r=lower_r, start=180 - tangent_angle, end=360 + tangent_angle
            ),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    plate = bore_pair(plate, hole_d, pitch, (upper_z + lower_z) / 2, thickness)
    return s3d.at(plate, rx=90, rz=90)


def bore_pair(plate, diameter, pitch, middle, thickness):
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, middle, thickness / 2)))
    return s3d.hole(plate, diameter, on=frames)
