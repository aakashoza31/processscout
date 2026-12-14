import sand3d as s3d
import math

RAIL_LENGTH = 700.0
BASE_WIDTH = 60.0
BASE_BOTTOM = -20.0
BASE_TOP = -16.0
CIRCLE_RADIUS = 6.0
TRIANGLE_APEX_Y = 2.0
TRIANGLE_SLOPE = math.sqrt(3.0)

triangle_half_width = (TRIANGLE_APEX_Y - BASE_TOP) / TRIANGLE_SLOPE
a = 1.0 + TRIANGLE_SLOPE ** 2
b = -2.0 * TRIANGLE_APEX_Y * TRIANGLE_SLOPE
c = TRIANGLE_APEX_Y ** 2 - CIRCLE_RADIUS ** 2
right_circle_x = (-b + math.sqrt(b * b - 4.0 * a * c)) / (2.0 * a)
right_circle_y = TRIANGLE_APEX_Y - TRIANGLE_SLOPE * right_circle_x
right_angle = math.degrees(math.atan2(right_circle_y, right_circle_x))
left_angle = 180.0 - right_angle
profile = s3d.poly([
    (-BASE_WIDTH / 2, BASE_BOTTOM + 7),
    (BASE_WIDTH / 2, BASE_BOTTOM + 7),
    (BASE_WIDTH / 2, BASE_TOP + 7),
    (triangle_half_width, BASE_TOP + 7),
    (right_circle_x, right_circle_y + 7),
    s3d.arc(center=(0, 7), r=CIRCLE_RADIUS, start=right_angle, end=left_angle),
    (-triangle_half_width, BASE_TOP + 7),
    (-BASE_WIDTH / 2, BASE_TOP + 7),
])
rail = s3d.extrude("Rail", profile, RAIL_LENGTH)