import math

import sand3d as s3d


def pivot_bracket_alone():
    b0 = pivot_bracket_body()
    return s3d.assembly("pivot_bracket_alone", b0)


def pivot_bracket_body():
    return s3d.group(
        "pivot_bracket_body",
        s3d.transform(pivot_bracket("pivot_bracket"), x=0, y=0, z=28.41, rx=0, ry=0, rz=0),
    )


def pivot_bracket(
    name,
    thickness=10,
    width=68.49,
    height=56.82,
    shaft_d=138.69,
    arc_angle=30,
    center_y=-46.55,
    center_z=13.65,
    upright_y=-25.22,
    flange=4,
    flange_reach=7,
    top_drop=4.4,
    arc_start=-5.3,
):
    r = shaft_d / 2
    end = arc_start - arc_angle
    start_y = center_y + r * math.cos(math.radians(arc_start))
    start_z = center_z + r * math.sin(math.radians(arc_start))
    outline = s3d.poly(
        [
            (-width / 2, -height / 2),
            (upright_y, height / 2 - flange),
            (upright_y, height / 2),
            (width / 2, height / 2 - top_drop),
            (width / 2 - flange / angle_factor(), height / 2 - top_drop - flange),
            (width / 2 - flange_reach, height / 2 - top_drop - flange + 0.5),
            (start_y, start_z),
            s3d.arc(center=(center_y, center_z), r=r, start=arc_start, end=end),
        ]
    )
    ob = s3d.extrude(name, outline, thickness, both=True)
    return s3d.at(ob, rx=90, rz=90)


def angle_factor():
    return 10
