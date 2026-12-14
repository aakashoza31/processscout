import sand3d as s3d
import math
OUTER_RADIUS = 50
OUTER_START_X = 16
OUTER_START_Y = -47.37
OUTER_END_X = -16
OUTER_END_Y = -47.37
PLATE_THICKNESS = 1
# Sketch hole centres (x, y) rounded to 0.01 mm, followed by their radii in mm.
HOLE_DATA = [(21.74, -23.61, 16), (0, 30.88, 18), (30.14, 9.80, 17), (-29.76, 17.45, 12), (0, -1.96, 13), (-9.80, -30.70, 15), (-33.50, -10.54, 14)]
CENTRE_Y = (OUTER_RADIUS + OUTER_START_Y) / 2
START_ANGLE = math.degrees(math.atan2(OUTER_START_Y, OUTER_START_X))
END_ANGLE = math.degrees(math.atan2(OUTER_END_Y, OUTER_END_X)) + 360
plate = s3d.extrude("Plate", s3d.poly([s3d.arc(center=(0, -CENTRE_Y), r=OUTER_RADIUS, start=START_ANGLE, end=END_ANGLE), (OUTER_START_X, OUTER_START_Y - CENTRE_Y)]), PLATE_THICKNESS)
for x, y, radius in HOLE_DATA:
    s3d.hole(plate, 2 * radius, on=(x, y - CENTRE_Y))