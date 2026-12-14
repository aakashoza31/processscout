import sand3d as s3d
import math

HEIGHT = 60.0
TOP_RADIUS = 19.52
ARC_END_RADIUS = 21.52
ARC_END_HEIGHT = 50.42
ARC_MID_RADIUS = 24.42
ARC_MID_HEIGHT = 56.02
CONE_JOIN_RADIUS = 3.87
CONE_JOIN_HEIGHT = 42.73
BASE_RADIUS = 41.6

x1, y1 = TOP_RADIUS, HEIGHT
x2, y2 = ARC_MID_RADIUS, ARC_MID_HEIGHT
x3, y3 = ARC_END_RADIUS, ARC_END_HEIGHT
det = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
center_x = ((x1*x1 + y1*y1) * (y2-y3) + (x2*x2 + y2*y2) * (y3-y1) + (x3*x3 + y3*y3) * (y1-y2)) / det
center_y = ((x1*x1 + y1*y1) * (x3-x2) + (x2*x2 + y2*y2) * (x1-x3) + (x3*x3 + y3*y3) * (x2-x1)) / det
arc_radius = math.hypot(x1-center_x, y1-center_y)
start_angle = math.degrees(math.atan2(y1-center_y, x1-center_x))
mid_angle = math.degrees(math.atan2(y2-center_y, x2-center_x))
end_angle = math.degrees(math.atan2(y3-center_y, x3-center_x))
ccw_sweep = (end_angle-start_angle) % 360
ccw_mid = (mid_angle-start_angle) % 360
sweep = ccw_sweep if ccw_mid <= ccw_sweep else ccw_sweep-360
end_angle = start_angle+sweep
profile = s3d.poly([(0, 0), (0, HEIGHT), (TOP_RADIUS, HEIGHT), s3d.arc(center=(center_x, center_y), r=arc_radius, start=start_angle, end=end_angle), (CONE_JOIN_RADIUS, CONE_JOIN_HEIGHT), (BASE_RADIUS, 0)])
solid = s3d.revolve("RevolvedSolid", profile)