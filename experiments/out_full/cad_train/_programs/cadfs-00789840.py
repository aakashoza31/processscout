import sand3d as s3d
import math

HALF_STRAIGHT = 6.5
HALF_HEIGHT = 6.0
LEFT_ARC_MID_X = -10.94
RIGHT_ARC_MID_X = 11.0
THICKNESS = 2.0
OFFSET = 25.0

left_center_x = (LEFT_ARC_MID_X**2 - HALF_STRAIGHT**2 - HALF_HEIGHT**2) / (2 * (LEFT_ARC_MID_X + HALF_STRAIGHT))
left_radius = ((left_center_x + HALF_STRAIGHT)**2 + HALF_HEIGHT**2) ** 0.5
right_center_x = (RIGHT_ARC_MID_X**2 - HALF_STRAIGHT**2 - HALF_HEIGHT**2) / (2 * (RIGHT_ARC_MID_X - HALF_STRAIGHT))
right_radius = ((HALF_STRAIGHT - right_center_x)**2 + HALF_HEIGHT**2) ** 0.5
x_center = (left_center_x - left_radius + right_center_x + right_radius) / 2
left_start = math.degrees(math.atan2(HALF_HEIGHT, -HALF_STRAIGHT - left_center_x))
left_end = 360 - left_start
right_end = math.degrees(math.atan2(HALF_HEIGHT, HALF_STRAIGHT - right_center_x))
plate = s3d.extrude("Plate", s3d.poly([
    (-HALF_STRAIGHT - x_center, HALF_HEIGHT),
    s3d.arc(center=(left_center_x - x_center, 0), r=left_radius, start=left_start, end=left_end),
    (HALF_STRAIGHT - x_center, -HALF_HEIGHT),
    s3d.arc(center=(right_center_x - x_center, 0), r=right_radius, start=-right_end, end=right_end),
]), THICKNESS)