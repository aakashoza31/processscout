import sand3d as s3d
import math
LENGTH = 533.4
TOP_LENGTH = 534.98
HEIGHT = 50.0
EXTRUDE_DEPTH = 12.7
ARC_MID_X = 559.99
ARC_MID_Y = 24.19
HOLE_DIAMETER = 10.3
FAR_HOLE_X = 474.98
FAR_HOLE_Y = 24.98
ax, ay = LENGTH, 0.0
bx, by = TOP_LENGTH, HEIGHT
mx, my = ARC_MID_X, ARC_MID_Y
det = 2.0 * (ax * (by - my) + bx * (my - ay) + mx * (ay - by))
arc_center_x = ((ax * ax + ay * ay) * (by - my) + (bx * bx + by * by) * (my - ay) + (mx * mx + my * my) * (ay - by)) / det
arc_center_y = ((ax * ax + ay * ay) * (mx - bx) + (bx * bx + by * by) * (ax - mx) + (mx * mx + my * my) * (bx - ax)) / det
arc_radius = math.hypot(ax - arc_center_x, ay - arc_center_y)
start_angle = math.degrees(math.atan2(ay - arc_center_y, ax - arc_center_x))
end_angle = math.degrees(math.atan2(by - arc_center_y, bx - arc_center_x))
while end_angle <= start_angle:
    end_angle += 360
profile = s3d.poly([(-280.0, -25.0), (LENGTH - 280.0, -25.0), s3d.arc(center=(arc_center_x - 280.0, arc_center_y - 25.0), r=arc_radius, start=start_angle, end=end_angle), (TOP_LENGTH - 280.0, 25.0), (-280.0, 25.0)])
bar = s3d.extrude("ParametricBar", profile, EXTRUDE_DEPTH)
s3d.hole(bar, HOLE_DIAMETER, on=[(FAR_HOLE_X - 280.0, FAR_HOLE_Y - 25.0), (arc_center_x - 280.0, arc_center_y - 25.0)])