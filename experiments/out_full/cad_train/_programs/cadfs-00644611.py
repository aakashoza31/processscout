import sand3d as s3d
import math

INNER_RADIUS = 6.0
OUTER_RADIUS = 9.0
DEPTH = 4.0
ARC_X = 7.62
ARC_Y = 4.79
FACET_X = 8.49
FACET_Y = 5.66
INNER_FACET_X = 5.66
INNER_FACET_Y = 8.49
LOWER_ARC_X = 4.79
LOWER_ARC_Y = 7.62

profile = s3d.poly([
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=math.degrees(math.atan2(-ARC_Y, ARC_X)), end=math.degrees(math.atan2(-ARC_Y, -ARC_X)) + 360),
    (-FACET_X, -FACET_Y),
    (-INNER_FACET_X, -INNER_FACET_Y),
    (-LOWER_ARC_X, -LOWER_ARC_Y),
    s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=math.degrees(math.atan2(-LOWER_ARC_Y, -LOWER_ARC_X)), end=math.degrees(math.atan2(-LOWER_ARC_Y, LOWER_ARC_X))),
    (INNER_FACET_X, -INNER_FACET_Y),
    (FACET_X, -FACET_Y),
])
body = s3d.extrude("Ring", profile, DEPTH)
s3d.hole(body, INNER_RADIUS * 2)