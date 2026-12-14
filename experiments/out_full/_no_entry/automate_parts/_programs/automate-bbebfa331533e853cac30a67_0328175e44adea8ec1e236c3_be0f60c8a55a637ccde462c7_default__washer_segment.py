import math

import sand3d as s3d


def washer_segment_alone():
    b0 = washer_segment_body()
    return s3d.assembly("washer_segment_alone", b0)


def washer_segment_body():
    return s3d.group(
        "washer_segment_body",
        s3d.transform(washer_segment("washer_segment"), x=0, y=0, z=11.25, rx=0, ry=0, rz=0),
    )


def washer_segment(
    name,
    outer_d=38,
    inner_d=21.4,
    thickness=2.5,
    center_z=-7.75,
    left_tip=0.3,
    left_step=1.9,
    left_top=3.9,
    left_outer_x=17,
    left_inner_x=15,
    right_outer_x=16.8,
    right_inner_x=14.8,
    right_step=1.8,
    right_drop=3.5,
):
    ro = outer_d / 2
    ri = inner_d / 2
    a_outer = 180 - math.degrees(math.asin(left_tip / ro))
    a_inner_left = 180 - math.degrees(math.asin(left_top / ri))
    a_inner_right = -math.degrees(math.asin(right_drop / ri))
    left_x = -math.sqrt(ro * ro - left_tip * left_tip)
    inner_left_x = -math.sqrt(ri * ri - left_top * left_top)
    inner_right_x = math.sqrt(ri * ri - right_drop * right_drop)
    outline = s3d.poly(
        [
            (ro, 0),
            s3d.arc(center=(0, 0), r=ro, start=0, end=a_outer),
            (left_inner_x * -1, left_tip),
            (-left_inner_x, left_step),
            (-left_outer_x, left_step),
            (-left_outer_x, left_top),
            (inner_left_x, left_top),
            s3d.arc(center=(0, 0), r=ri, start=a_inner_left, end=a_inner_right),
            (right_outer_x, -right_drop),
            (right_outer_x, -right_step),
            (right_inner_x, -right_step),
            (right_inner_x, 0),
        ]
    )
    part = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(part, rx=90, z=center_z)
