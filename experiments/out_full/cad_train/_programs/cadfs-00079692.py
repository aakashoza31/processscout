import sand3d as s3d
import math

AXIS_X = -48.5
RIGHT_END_X = -3.21
OUTER_RADIUS = 9.525
INNER_RADIUS = 3.175
SHOULDER_RADIUS = 5.09
RIGHT_BARREL_X = -8.8
RIGHT_SHOULDER_X = -13.24
LEFT_SHOULDER_X = -15.03
LEFT_BARREL_START_X = -19.47
LEFT_BARREL_END_X = -25.06
INNER_BARREL_X = -31.41
FILLET_START = (RIGHT_SHOULDER_X, SHOULDER_RADIUS)
FILLET_MID = (-14.13, 4.72)
FILLET_END = (LEFT_SHOULDER_X, SHOULDER_RADIUS)
x1, y1 = FILLET_START
x2, y2 = FILLET_MID
x3, y3 = FILLET_END
determinant = 2 * (x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
arc_cx = ((x1*x1+y1*y1)*(y2-y3) + (x2*x2+y2*y2)*(y3-y1) + (x3*x3+y3*y3)*(y1-y2)) / determinant
arc_cy = ((x1*x1+y1*y1)*(x3-x2) + (x2*x2+y2*y2)*(x1-x3) + (x3*x3+y3*y3)*(x2-x1)) / determinant
arc_radius = math.hypot(x1-arc_cx, y1-arc_cy)
arc_start = math.degrees(math.atan2(y1-arc_cy, x1-arc_cx))
arc_end = math.degrees(math.atan2(y3-arc_cy, x3-arc_cx))
if arc_end < arc_start:
    arc_end += 360
arc_mid = math.degrees(math.atan2(y2-arc_cy, x2-arc_cx))
if arc_mid < arc_start:
    arc_mid += 360
if arc_mid > arc_end:
    arc_end -= 360
    while arc_mid < arc_end:
        arc_mid += 360
profile = s3d.poly([
    (0, RIGHT_END_X-INNER_BARREL_X), (OUTER_RADIUS, RIGHT_END_X-INNER_BARREL_X),
    (OUTER_RADIUS, RIGHT_BARREL_X-INNER_BARREL_X), (SHOULDER_RADIUS, RIGHT_SHOULDER_X-INNER_BARREL_X),
    s3d.arc(center=(arc_cy, arc_cx-INNER_BARREL_X), r=arc_radius, start=90-arc_end, end=90-arc_start),
    (OUTER_RADIUS, LEFT_BARREL_START_X-INNER_BARREL_X), (OUTER_RADIUS, LEFT_BARREL_END_X-INNER_BARREL_X),
    (INNER_RADIUS, LEFT_BARREL_END_X-INNER_BARREL_X), (INNER_RADIUS, 0), (0, 0),
])
part = s3d.revolve("RevolvedSolid", profile)
part = s3d.transform(part, x=-(RIGHT_END_X+INNER_BARREL_X)/2, y=0, z=OUTER_RADIUS, ry=90)
