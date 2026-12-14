import math

import sand3d as s3d


def scissor_half_alone():
    b0 = scissor_half_body()
    return s3d.assembly("scissor_half_alone", b0)


def scissor_half_body():
    return s3d.group(
        "scissor_half_body",
        s3d.transform(scissor_half("scissor_half"), x=0, y=0, z=31.38, rx=0, ry=0, rz=0),
    )


def scissor_half(
    name,
    length=188.89,
    thickness=8,
    height=62.76,
    eye_d=50,
    bore_d=30,
    blade_t=3,
    eye_x=-67.38,
    eye_z=-4.32,
    shoulder_x=-5.56,
    shoulder_z=11.38,
    neck_x=-40.15,
):
    eye = s3d.extrude(name, s3d.circle(eye_d), thickness, both=True)
    eye = s3d.hole(eye, bore_d)
    eye = s3d.fillet(eye, blade_t, edges="top bottom")
    eye = s3d.at(eye, x=eye_x, z=eye_z, rx=90)
    outline = blade_outline(length, shoulder_x, shoulder_z, neck_x, height)
    blade = s3d.at(s3d.extrude("blade", outline, blade_t), rx=90)
    return s3d.join(eye, blade)


def blade_outline(length, shoulder_x, shoulder_z, neck_x, height):
    radius = height / 2 - shoulder_z
    lower_r = 42.31
    return s3d.poly(
        [
            (-55, 12),
            s3d.arc(center=(neck_x, height / 2), r=radius, start=230, end=330),
            s3d.arc(center=(shoulder_x, shoulder_z), r=radius, start=150, end=90),
            s3d.spline(
                [
                    (shoulder_x, height / 2),
                    (length / 4, height / 2 - 2),
                    (length / 2, shoulder_z + 10),
                ],
                tangents=((1, 0), (1, -0.15)),
            ),
            (shoulder_x, shoulder_z),
            s3d.arc(center=(shoulder_x, shoulder_z - lower_r), r=lower_r, start=90, end=155),
            (-55, -17),
        ]
    )
