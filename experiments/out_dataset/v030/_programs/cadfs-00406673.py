import sand3d as s3d
import math
OUTER_RADIUS = 34.925
INNER_RADIUS = 27.94
OUTER_END_X = -34.43
OUTER_END_Y = 5.88
INNER_END_X = -27.32
INNER_END_Y = 5.88
DEPTH = 12.7
OUTER_LOWER_ANGLE = math.degrees(math.atan2(-OUTER_END_Y, OUTER_END_X))
OUTER_UPPER_ANGLE = math.degrees(math.atan2(OUTER_END_Y, OUTER_END_X))
INNER_LOWER_ANGLE = math.degrees(math.atan2(-INNER_END_Y, INNER_END_X))
INNER_UPPER_ANGLE = math.degrees(math.atan2(INNER_END_Y, INNER_END_X))
profile = s3d.poly([
    s3d.arc((0, 0), OUTER_RADIUS, start=OUTER_LOWER_ANGLE, end=OUTER_UPPER_ANGLE),
    (INNER_END_X, INNER_END_Y),
    s3d.arc((0, 0), INNER_RADIUS, start=INNER_UPPER_ANGLE, end=INNER_LOWER_ANGLE),
    (OUTER_END_X, -OUTER_END_Y),
])
part = s3d.extrude("C-shaped ring", profile, DEPTH)