import math

import sand3d as s3d


def saw_blade_alone():
    b0 = saw_blade_body()
    return s3d.assembly("saw_blade_alone", b0)


def saw_blade_body():
    return s3d.group(
        "saw_blade_body",
        s3d.transform(saw_blade("saw_blade"), x=0, y=0, z=154, rx=0, ry=0, rz=0),
    )


def saw_blade(
    name,
    thickness=10,
    width=517.28,
    height=307.99,
    notch_y=-48,
    notch_z=117,
    left_bottom=-91,
    crown_y=97,
    crown_z=122,
    tip_z=66,
    arc_y=27.14,
    arc_z=216.73,
    arc_d=235.98,
    corner_y=147.3,
    corner_z=-104,
    corner_d=100,
):
    outline = s3d.poly(
        [
            (-width / 2, left_bottom),
            (-width / 2, height / 2 - 5),
            (-width / 2 + 25, height / 2),
            (-width / 2 + 25, 99),
            (-193, 92),
            s3d.tangent_arc((-185, 84)),
            s3d.tangent_arc((-177, 77)),
            (-70, 61),
            s3d.tangent_arc((-60, 69)),
            (notch_y - 5, notch_z - 5),
            s3d.tangent_arc((notch_y + 3, notch_z)),
            (17, 99),
            s3d.arc(center=(arc_y, arc_z), r=arc_d / 2, start=-95, end=-54),
            (width / 2, tip_z),
            (
                corner_y + corner_d / 2 * math.cos(math.radians(19)),
                corner_z - corner_d / 2 * math.sin(math.radians(19)),
            ),
            s3d.arc(center=(corner_y, corner_z), r=corner_d / 2, start=-19, end=-99),
            (-width / 2, left_bottom),
        ]
    )
    blade = s3d.extrude(name, outline, thickness, both=True)
    blade = drill_mounts(
        blade, 7, (-width / 2 + 12.5, height / 2 - 13), (notch_y + 7, notch_z - 12)
    )
    return s3d.at(blade, rx=90, rz=90)


def drill_mounts(blade, diameter, first, second):
    return s3d.hole(blade, diameter, on=[first, second])
