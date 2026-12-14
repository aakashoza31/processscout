import sand3d as s3d
import math

HALF_WIDTH = 14.9
BOTTOM_Y = 0
PROFILE_HEIGHT = 15
CIRCLE_CENTER_Y = -13.5
CIRCLE_RADIUS = 28.5
EXTRUSION_OFFSET = 25
EXTRUSION_DEPTH = 3

right_angle = math.degrees(math.acos(HALF_WIDTH / CIRCLE_RADIUS))
arch = s3d.extrude("ExtrudedArch", s3d.poly([(-HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, BOTTOM_Y), (HALF_WIDTH, CIRCLE_CENTER_Y + math.sqrt(CIRCLE_RADIUS * CIRCLE_RADIUS - HALF_WIDTH * HALF_WIDTH)), s3d.arc(center=(0, CIRCLE_CENTER_Y), r=CIRCLE_RADIUS, start=right_angle, end=180-right_angle)]), EXTRUSION_DEPTH)