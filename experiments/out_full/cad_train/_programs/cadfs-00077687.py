import sand3d as s3d

EXTRUSION_DEPTH = 152.4
LEFT_X = -52.4
JOIN_X = 4.75
RIGHT_X = 52.4
BOTTOM_Y = -30.18
LEFT_TOP_Y = -11.13
INNER_TOP_Y = -7.94
RIGHT_BOTTOM_Y = 17.47
DIAGONAL_END_X = 38.03
ARC_END_X = 38.11
ARC_END_Y = 3.18
ARC_JOIN_X = 23.81
ARC_JOIN_Y = -17.47
ARC_START_X = 11.1
TOP_Y = 30.18

profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (LEFT_X, LEFT_TOP_Y),
    (JOIN_X, LEFT_TOP_Y),
    (JOIN_X, INNER_TOP_Y),
    (DIAGONAL_END_X, TOP_Y),
    (RIGHT_X, TOP_Y),
    (RIGHT_X, RIGHT_BOTTOM_Y),
    s3d.spline([
        (RIGHT_X, RIGHT_BOTTOM_Y),
        (43.44, 12.14),
        (ARC_END_X, ARC_END_Y),
        (32.87, -5.88),
        (ARC_JOIN_X, -11.12),
    ]),
    (ARC_JOIN_X, ARC_JOIN_Y),
    s3d.spline([
        (ARC_JOIN_X, ARC_JOIN_Y),
        (14.82, -21.2),
        (ARC_START_X, BOTTOM_Y),
    ]),
    (JOIN_X, BOTTOM_Y),
])
part = s3d.extrude("ParametricExtrusion", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(LEFT_X + RIGHT_X) / 2, y=-(BOTTOM_Y + TOP_Y) / 2)