import math
import sand3d as s3d


def scissors():
    upper_scissor_arm = upper_scissor_arm_body()
    lower_scissor_arm = scissor_arm(upper_scissor_arm, "lower_scissor_arm", x=-23.3, y=0.03, z=52.03, rx=90)
    return s3d.assembly("scissors", upper_scissor_arm, lower_scissor_arm)


def scissor_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lower_scissor_arm = s3d.at(lower_scissor_arm_body(name), on=frame)
    s3d.joint(f"{name}_spin", lower_scissor_arm, frame, kind="continuous")
    return lower_scissor_arm


def upper_scissor_arm_body():
    scissor_half_2 = scissor_half("scissor_half_2")
    return s3d.group("upper_scissor_arm", s3d.transform(scissor_half_2, x=-0.03, y=3.03, z=31.35))


def lower_scissor_arm_body(name):
    piece = scissor_half(f"{name}_piece")
    return s3d.group(name, s3d.transform(piece, x=23.26, y=20.68, z=3, rx=90))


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
