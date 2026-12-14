import math

import sand3d as s3d


def left_link_arm_alone():
    b0 = left_link_arm_body()
    return s3d.assembly("left_link_arm_alone", b0)


def left_link_arm_body():
    return s3d.group(
        "left_link_arm_body",
        s3d.transform(left_link_arm("left_link_arm"), x=0, y=0, z=55, rx=0, ry=0, rz=0),
    )


def left_link_arm(
    name, span_x=101, span_z=100, thickness=2, shaft_d=10, bore_d=5, bore_x=7.86, bore_z=7.79
):
    center_span = math.sqrt(span_x**2 + span_z**2)
    angle = math.degrees(math.atan2(span_z, span_x))
    outline = s3d.extrude(name, s3d.slot(center_span + shaft_d, shaft_d), thickness, both=True)
    s3d.hole(
        outline,
        bore_d,
        on=[
            (center_span / 2, 0),
            (-center_span / 2, 0),
            ((bore_x * span_x + bore_z * span_z) / center_span, 0),
        ],
    )
    return s3d.at(outline, rx=90, ry=-angle)
