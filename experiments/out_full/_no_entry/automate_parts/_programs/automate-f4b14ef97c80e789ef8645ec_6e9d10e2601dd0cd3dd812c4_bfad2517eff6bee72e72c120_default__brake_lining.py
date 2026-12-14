import math

import sand3d as s3d


def brake_lining_alone():
    b0 = brake_lining_body()
    return s3d.assembly("brake_lining_alone", b0)


def brake_lining_body():
    return s3d.group(
        "brake_lining_body",
        s3d.transform(brake_lining("brake_lining"), x=0, y=0, z=67.5, rx=0, ry=0, rz=0),
    )


def brake_lining(name, depth=32, height=135, inner_d=183, outer_d=196, center_x=-79.89, end_r=10):
    ri = inner_d / 2
    ro = outer_d / 2
    end_z = height / 2 - end_r
    end_x = center_x + math.sqrt((ro - end_r) ** 2 - end_z**2)
    outer_angle = math.degrees(math.atan2(end_z, end_x - center_x))
    inner_angle = math.degrees(math.asin(height / (2 * ri)))
    inner_x = center_x + math.sqrt(ri**2 - (height / 2) ** 2)
    profile = s3d.poly(
        [
            (inner_x, -height / 2),
            (end_x, -height / 2),
            s3d.arc(center=(end_x, -end_z), r=end_r, start=-90, end=-outer_angle),
            s3d.arc(center=(center_x, 0), r=ro, start=-outer_angle, end=outer_angle),
            s3d.arc(center=(end_x, end_z), r=end_r, start=outer_angle, end=90),
            (inner_x, height / 2),
            s3d.arc(center=(center_x, 0), r=ri, start=inner_angle, end=-inner_angle),
        ]
    )
    lining = s3d.extrude(name, profile, depth, both=True)
    return s3d.at(lining, rx=90)
