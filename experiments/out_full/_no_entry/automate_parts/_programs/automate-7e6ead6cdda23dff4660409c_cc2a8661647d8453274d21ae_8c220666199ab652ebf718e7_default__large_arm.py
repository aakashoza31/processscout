import math

import sand3d as s3d


def large_arm_alone():
    b0 = large_arm_body()
    return s3d.assembly("large_arm_alone", b0)


def large_arm_body():
    return s3d.group(
        "large_arm_body",
        s3d.transform(large_arm("large_arm"), x=0, y=0, z=82.89, rx=0, ry=0, rz=0),
    )


def large_arm(name, w=181.66, t=5, h=165.78):
    # Side outline coordinates follow the arm's rounded end bosses and the concave inner elbow.
    profile = s3d.poly(
        [
            (-25.62, 82.89),
            (-18, 81),
            (-10, 74),
            (25, 39),
            (50, 14),
            (70, -18),
            (90.83, -60),
            (90.83, -70.39),
            (87, -79),
            (78.33, -82.89),
            (70, -80),
            (42, -54),
            (15, -27),
            (0, 0),
            (-18, 34),
            (-28, 39),
            (-38, 37),
            (-62, 12),
            (-70, 5),
            (-78.33, 4.54),
            (-87, 8),
            (-90.83, 17.04),
            (-88, 26),
            (-52, 63),
        ]
    )
    arm = s3d.extrude(name, profile, t, both=True)
    s3d.hole(arm, 10, on=[(-78.33, 17.04), (-25.62, 70.39), (78.33, -70.39), (26.36, 0)])
    s3d.hole(arm, 30, on=[(-32.23, 24.57)])
    return s3d.at(arm, rx=90)
