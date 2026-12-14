import math

import sand3d as s3d


def rod_eye_alone():
    b0 = rod_eye_body()
    return s3d.assembly("rod_eye_alone", b0)


def rod_eye_body():
    return s3d.group(
        "rod_eye_body",
        s3d.transform(rod_eye("rod_eye"), x=0, y=0, z=14.77, rx=0, ry=0, rz=0),
    )


def rod_eye(
    name,
    width=12.6,
    length=38.96,
    height=29.54,
    shaft_d=25.11,
    bore_d=12.58,
    eye_y=4.04,
    crown_d=1.18,
    shank_l=14.95,
):
    radius = height / 2
    angle = math.degrees(math.asin(width / 2 / radius))
    rim = crown_d / 2 + math.sqrt(radius**2 - (width / 2) ** 2)
    profile = s3d.poly(
        [
            (0, -width / 2),
            (rim, -width / 2),
            s3d.arc(center=(crown_d / 2, 0), r=radius, start=-angle, end=angle),
            (0, width / 2),
        ]
    )
    eye = s3d.at(s3d.revolve(name, profile), ry=90, y=eye_y)
    shank = s3d.at(
        s3d.extrude("shank", s3d.circle(shaft_d), shank_l, both=True),
        rx=90,
        y=-length / 2 + shank_l / 2,
    )
    clip = s3d.extrude("clip", s3d.rect(width, length * 2), height * 2, both=True)
    shank = s3d.intersect(shank, clip)
    eye = s3d.join(eye, shank)
    return eye_bore(eye, bore_d)


def eye_bore(ob, diameter):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, 4.04, 0), normal=(1, 0, 0)))
