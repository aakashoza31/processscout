import math

import sand3d as s3d


def shear_arm_alone():
    b0 = shear_arm_body()
    return s3d.assembly("shear_arm_alone", b0)


def shear_arm_body():
    return s3d.group(
        "shear_arm_body",
        s3d.transform(shear_arm("shear_arm"), x=0, y=0, z=13.3, rx=0, ry=0, rz=0),
    )


def shear_arm(
    name,
    length=133.47,
    width=12.7,
    height=26.6,
    blade_d=89.83,
    blade_x=-24.9,
    blade_z=-31.62,
    end_d=9.86,
    end_x=61.81,
    end_z=-8.37,
    hole_d=7.62,
):
    top = end_z + end_d / 2
    angle = math.degrees(math.asin((top - blade_z) / (blade_d / 2)))
    # Side-profile breakpoints are the measured flat cutting edge and heel.
    outline = s3d.poly(
        [
            (-length / 2, -7.49),
            s3d.arc(center=(blade_x, blade_z), r=blade_d / 2, start=angle + 100, end=angle),
            (end_x, top),
            s3d.arc(center=(end_x, end_z), r=end_d / 2, start=90, end=-100),
            (10.5, -height / 2),
            (3, -7.49),
            (-12, -7.49),
            (-18.3, 3.2),
            (-24, -2.64),
            (-28, -2.64),
            (-29, -1.3),
            (-30, -2.64),
            (-32, -2.64),
            (-33, -1.3),
            (-34, -2.64),
            (-36, -2.64),
            (-37, -1.3),
            (-38, -2.64),
            (-40, -2.64),
            (-41, -1.3),
            (-42, -2.64),
            (-47, -2.64),
        ]
    )
    arm = s3d.extrude(name, outline, width, both=True)
    arm = arm_bore(arm, hole_d, -6.22, 1.45)
    return s3d.at(arm, rx=90)


def arm_bore(arm, diameter, x, z):
    return s3d.hole(arm, diameter, on=(x, z))
