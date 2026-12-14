import sand3d as s3d

TOP_Y = 321.54
TOP_X = 373.23
SHOULDER_X = 502.06
SHOULDER_Y = 250.56
SIDE_X = 616.5
SIDE_Y = 69.46
LOWER_SIDE_X = 587.83
LOWER_SIDE_Y = -38.54
BOTTOM_CORNER_X = 151.6
BOTTOM_CORNER_Y = -270.25
BOTTOM_Y = -288.06
BOTTOM_FLAT_HALF_WIDTH = 80.11
THICKNESS = 12.7

# PROFILE is the source outline's six circular-arc midpoints, rounded to 0.01 mm.
PROFILE = [
    (0, TOP_Y), (TOP_X, TOP_Y),
    s3d.arc(through=(446.77, 302.62), to=(SHOULDER_X, SHOULDER_Y)),
    (SIDE_X, SIDE_Y),
    s3d.arc(through=(625.74, 9.20), to=(LOWER_SIDE_X, LOWER_SIDE_Y)),
    (BOTTOM_CORNER_X, BOTTOM_CORNER_Y),
    s3d.arc(through=(116.95, -283.54), to=(BOTTOM_FLAT_HALF_WIDTH, BOTTOM_Y)),
    (-BOTTOM_FLAT_HALF_WIDTH, BOTTOM_Y),
    s3d.arc(through=(-116.95, -283.54), to=(-BOTTOM_CORNER_X, BOTTOM_CORNER_Y)),
    (-LOWER_SIDE_X, LOWER_SIDE_Y),
    s3d.arc(through=(-625.74, 9.20), to=(-SIDE_X, SIDE_Y)),
    (-SHOULDER_X, SHOULDER_Y),
    s3d.arc(through=(-446.77, 302.62), to=(-TOP_X, TOP_Y)),
    (0, TOP_Y),
]
part = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), THICKNESS)
s3d.at(part, y=-16.74, z=0)
