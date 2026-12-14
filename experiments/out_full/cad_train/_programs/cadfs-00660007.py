import sand3d as s3d
import math

OUTER_END_X = -432.28
OUTER_END_Y = 124.79
OUTER_MID_X = -550.0
OUTER_START_X = 0.0
OUTER_HALF_HEIGHT = 150.0
INNER_END_X = -432.19
INNER_END_Y = 123.29
INNER_MID_X = -548.5
INNER_START_X = -1.5
INNER_HALF_HEIGHT = 148.41
EXTRUSION_DEPTH = 60.0

outer_center_x = (OUTER_END_X**2 + OUTER_END_Y**2 - OUTER_MID_X**2) / (2 * (OUTER_END_X - OUTER_MID_X))
outer_radius = math.hypot(OUTER_END_X - outer_center_x, OUTER_END_Y)
inner_center_x = (INNER_END_X**2 + INNER_END_Y**2 - INNER_MID_X**2) / (2 * (INNER_END_X - INNER_MID_X))
inner_radius = math.hypot(INNER_END_X - inner_center_x, INNER_END_Y)

outer_top_angle = math.degrees(math.atan2(OUTER_END_Y, OUTER_END_X - outer_center_x))
outer_bottom_angle = 360 - outer_top_angle
inner_top_angle = math.degrees(math.atan2(INNER_END_Y, INNER_END_X - inner_center_x))
inner_bottom_angle = -inner_top_angle

profile = s3d.poly([
    (OUTER_START_X, OUTER_HALF_HEIGHT),
    s3d.arc(center=(outer_center_x, 0), r=outer_radius, start=outer_top_angle, end=outer_bottom_angle),
    (OUTER_START_X, -OUTER_HALF_HEIGHT),
    (INNER_START_X, -INNER_HALF_HEIGHT),
    s3d.arc(center=(inner_center_x, 0), r=inner_radius, start=inner_bottom_angle, end=inner_top_angle - 360),
    (INNER_START_X, INNER_HALF_HEIGHT),
])

s3d.extrude("ParametricUStrip", profile, EXTRUSION_DEPTH)