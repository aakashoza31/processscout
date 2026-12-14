import math

import sand3d as s3d


def right_link_arm_alone():
    b0 = right_link_arm_body()
    return s3d.assembly("right_link_arm_alone", b0)


def right_link_arm_body():
    return s3d.group(
        "right_link_arm_body",
        s3d.transform(right_link_arm("right_link_arm"), x=0, y=0, z=55, rx=0, ry=0, rz=0),
    )


def right_link_arm(name, span=152.1, width=10, thickness=2, bore=5):
    plate = s3d.extrude(name, s3d.slot(span, width), thickness, both=True)
    plate = s3d.at(plate, rz=-45)
    plate = s3d.transform(plate, rx=90)
    s3d.hole(plate, bore, on=[(-50.5, 0, 50), (-7.86, 0, 7.79)])
    return plate
