import sand3d as s3d
import math

START_X = 55.85
START_Y = 26.33
MID_X = -61.75
MID_Y = 0.236
END_X = 55.65
END_Y = -26.75
RIGHT_X = 91.44
DEPTH = 25.4

# Circle centre and radius determined by the three sketch points.
ax, ay = START_X, START_Y
bx, by = MID_X, MID_Y
cx, cy = END_X, END_Y
den = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
a2, b2, c2 = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
center_x = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / den
center_y = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / den
radius = math.hypot(ax - center_x, ay - center_y)
start_angle = math.degrees(math.atan2(ay - center_y, ax - center_x))
end_angle = math.degrees(math.atan2(cy - center_y, cx - center_x))
mid_angle = math.degrees(math.atan2(by - center_y, bx - center_x))
ccw_span = (end_angle - start_angle) % 360
ccw_mid_span = (mid_angle - start_angle) % 360
arc_end = start_angle + (ccw_span if ccw_mid_span <= ccw_span else ccw_span - 360)
profile = s3d.poly([
    s3d.arc(center=(center_x, center_y), r=radius, start=start_angle, end=arc_end),
    (RIGHT_X, END_Y),
    (RIGHT_X, START_Y),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)