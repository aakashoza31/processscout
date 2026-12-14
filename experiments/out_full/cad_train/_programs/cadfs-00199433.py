import sand3d as s3d
import math

OUTER_RADIUS = 7.07
INNER_ARC_RADIUS = 2.7
INNER_HALF_HEIGHT = 1.9
THICKNESS = 2.0

TRANSITION_X = math.sqrt(INNER_ARC_RADIUS * INNER_ARC_RADIUS - INNER_HALF_HEIGHT * INNER_HALF_HEIGHT)
ARC_ANGLE = math.degrees(math.asin(INNER_HALF_HEIGHT / INNER_ARC_RADIUS))
outer = s3d.extrude("washer", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
opening = s3d.poly([
    (TRANSITION_X, INNER_HALF_HEIGHT),
    (-TRANSITION_X, INNER_HALF_HEIGHT),
    s3d.arc(center=(0, 0), r=INNER_ARC_RADIUS, start=180-ARC_ANGLE, end=180+ARC_ANGLE),
    (-TRANSITION_X, -INNER_HALF_HEIGHT),
    (TRANSITION_X, -INNER_HALF_HEIGHT),
    s3d.arc(center=(0, 0), r=INNER_ARC_RADIUS, start=360-ARC_ANGLE, end=360+ARC_ANGLE),
])
tool = s3d.extrude("opening", opening, THICKNESS + 2)
tool = s3d.at(tool, z=-1)
s3d.cut(outer, tool)
s3d.at(outer, x=0, z=0)