import sand3d as s3d
import math

OUTER_RADIUS = 60
INNER_RADIUS = 58
WALL_HEIGHT = 70
BOTTOM_THICKNESS = 10
NOTCH_HALF_WIDTH = 12.5
NOTCH_INNER_X = -47.64
NOTCH_ARC_X = -56.64

cup = s3d.cylinder("Cup", 2 * OUTER_RADIUS, WALL_HEIGHT)
interior = s3d.at(s3d.cylinder("Interior", 2 * INNER_RADIUS, WALL_HEIGHT - BOTTOM_THICKNESS), z=BOTTOM_THICKNESS)
s3d.cut(cup, interior)
notch_profile = s3d.poly([
    s3d.arc(center=(0, 0), r=INNER_RADIUS, start=math.degrees(math.atan2(NOTCH_HALF_WIDTH, NOTCH_ARC_X)), end=math.degrees(math.atan2(-NOTCH_HALF_WIDTH, NOTCH_ARC_X))),
    (NOTCH_INNER_X, NOTCH_HALF_WIDTH),
    (NOTCH_INNER_X, -NOTCH_HALF_WIDTH),
])
notch = s3d.at(s3d.extrude("BottomCut", notch_profile, BOTTOM_THICKNESS + 2), z=-1)
s3d.cut(cup, notch)
