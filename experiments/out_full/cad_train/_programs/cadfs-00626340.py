import sand3d as s3d
import math

HALF_UPPER_WIDTH = 25.27
UPPER_END_Y = 48.26
UPPER_MID_Y = 76.2
HALF_LOWER_WIDTH = 20.22
LOWER_END_Y = -2.032
LOWER_MID_Y = -20.32
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 25.4

upper_center_y = (UPPER_MID_Y**2 - UPPER_END_Y**2 - HALF_UPPER_WIDTH**2) / (2 * (UPPER_MID_Y - UPPER_END_Y))
upper_radius = math.hypot(HALF_UPPER_WIDTH, UPPER_END_Y - upper_center_y)
upper_start = math.degrees(math.atan2(UPPER_END_Y - upper_center_y, HALF_UPPER_WIDTH))
upper_end = math.degrees(math.atan2(UPPER_END_Y - upper_center_y, -HALF_UPPER_WIDTH)) + 360
lower_radius = math.hypot(HALF_LOWER_WIDTH, LOWER_END_Y)
lower_start = math.degrees(math.atan2(LOWER_END_Y, -HALF_LOWER_WIDTH)) + 360
lower_end = math.degrees(math.atan2(LOWER_END_Y, HALF_LOWER_WIDTH)) + 360
profile = s3d.poly([
    (HALF_LOWER_WIDTH, LOWER_END_Y),
    (HALF_UPPER_WIDTH, UPPER_END_Y),
    s3d.arc(center=(0, upper_center_y), r=upper_radius, start=upper_start, end=upper_end),
    (-HALF_LOWER_WIDTH, LOWER_END_Y),
    s3d.arc(center=(0, 0), r=lower_radius, start=lower_start, end=lower_end),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
