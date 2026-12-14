import sand3d as s3d
import math
OUTER_RADIUS = 50.235
TAB_HALF_WIDTH = 17.15
TAB_START_Y = 47.22
TAB_END_Y = 62.46
HOLE_RADIUS = 6.5
HOLE_X_OFFSET = 12.5
HOLE_Y_OFFSET = 14.555
OFFSET_DISTANCE = 25.0
THICKNESS = 7.0

start_angle = math.degrees(math.atan2(TAB_START_Y, -TAB_HALF_WIDTH))
y_center = (TAB_END_Y - TAB_START_Y) / 2
plate = s3d.extrude("Plate", s3d.poly([(-TAB_HALF_WIDTH, TAB_START_Y), s3d.arc((0, 0), OUTER_RADIUS, start=start_angle, end=360-start_angle), (TAB_HALF_WIDTH, TAB_END_Y), (-TAB_HALF_WIDTH, TAB_END_Y)]), THICKNESS)
plate = s3d.at(plate, y=-y_center)
s3d.hole(plate, HOLE_RADIUS * 2, on=[s3d.Frame((0, HOLE_Y_OFFSET-y_center, 0)), s3d.Frame((HOLE_X_OFFSET, -HOLE_Y_OFFSET-y_center, 0)), s3d.Frame((-HOLE_X_OFFSET, -HOLE_Y_OFFSET-y_center, 0))])