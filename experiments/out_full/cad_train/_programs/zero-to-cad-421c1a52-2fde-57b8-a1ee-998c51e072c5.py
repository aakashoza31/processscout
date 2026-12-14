import sand3d as s3d
import math

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
THICKNESS = 15.0
ARC_RADIUS = 20.0
HEX_FLAT = 12.0
CHAMFER_DISTANCE = 1.5

half_length = OUTER_LENGTH / 2
half_width = OUTER_WIDTH / 2
arc_mid_x = half_length + ARC_RADIUS
arc_center_x = (arc_mid_x ** 2 - half_length ** 2 - half_width ** 2) / (2 * (arc_mid_x - half_length))
arc_circle_radius = math.sqrt((half_length - arc_center_x) ** 2 + half_width ** 2)
arc_start = math.degrees(math.atan2(-half_width, half_length - arc_center_x))
arc_end = math.degrees(math.atan2(half_width, half_length - arc_center_x))

profile = s3d.poly([
    (-half_length, -half_width),
    (half_length, -half_width),
    s3d.arc(center=(arc_center_x, 0), r=arc_circle_radius, start=arc_start, end=arc_end),
    (-half_length, half_width),
])
body = s3d.extrude("body", profile, THICKNESS)
s3d.hole(body, HEX_FLAT, on=(0, 0))
s3d.chamfer(body, CHAMFER_DISTANCE, edges="all")