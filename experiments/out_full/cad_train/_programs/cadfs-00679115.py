import sand3d as s3d
import math

LENGTH = 254.0
BASE_HEIGHT = 50.8
RAMP_START_X = 152.4
RAMP_END_X = 119.3
RAMP_END_Y = 185.5
NOTCH_X = 68.5
NOTCH_Y = 134.7
THICKNESS = 203.2
HOLE_RADIUS = 38.1
HOLE_CENTER_X = 186.65
HOLE_CENTER_Y = 118.15
HOLE_CENTER_OFFSET = -3.98

ramp_dx = RAMP_END_X - LENGTH
ramp_dy = RAMP_END_Y - BASE_HEIGHT
ramp_length = math.hypot(ramp_dx, ramp_dy)
normal_x = ramp_dy / ramp_length
normal_y = -ramp_dx / ramp_length
hole_x = HOLE_CENTER_X + normal_x * HOLE_CENTER_OFFSET - LENGTH / 2
hole_y = HOLE_CENTER_Y + normal_y * HOLE_CENTER_OFFSET - RAMP_END_Y / 2
part = s3d.extrude("Part", s3d.poly([(-LENGTH / 2, -RAMP_END_Y / 2), (LENGTH / 2, -RAMP_END_Y / 2), (LENGTH / 2, BASE_HEIGHT - RAMP_END_Y / 2), (RAMP_END_X - LENGTH / 2, RAMP_END_Y / 2), (NOTCH_X - LENGTH / 2, NOTCH_Y - RAMP_END_Y / 2), (RAMP_START_X - LENGTH / 2, BASE_HEIGHT - RAMP_END_Y / 2), (-LENGTH / 2, BASE_HEIGHT - RAMP_END_Y / 2)]), THICKNESS)
s3d.hole(part, HOLE_RADIUS * 2, on=(hole_x, hole_y))