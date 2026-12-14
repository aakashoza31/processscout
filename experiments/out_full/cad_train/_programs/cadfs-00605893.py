import sand3d as s3d
import math
PLATE_WIDTH = 40.0
PLATE_HEIGHT = 40.0
PLATE_DEPTH = 9.5
CORNER_RADIUS = 5.0
DRAFT_ANGLE = 3.0
EMBOSS_DEPTH = 10.0
PLATE_CENTER_X = 14.15
PLATE_CENTER_Y = -3.29
DRAFT_DELTA = PLATE_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
TOP_WIDTH = PLATE_WIDTH - 2.0 * DRAFT_DELTA
TOP_HEIGHT = PLATE_HEIGHT - 2.0 * DRAFT_DELTA
plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_DEPTH, taper=DRAFT_ANGLE)
plate = s3d.at(plate, z=EMBOSS_DEPTH)
# Rounded to 0.01 mm: fitted rear-projection outlines from the sketch.
LEFT_PROFILE = [(15.44, -5.94), (9.41, -4.36), (3.01, -4.95), (0.00, -14.45), (4.36, -18.52), (9.60, -19.49), (15.21, -18.34)]
RIGHT_PROFILE = [(15.44, -5.94), (21.53, -4.59), (27.91, -5.41), (30.56, -15.02), (26.04, -18.93), (20.78, -19.70), (15.21, -18.34)]
CENTER_PROFILE = [(5.70, -3.94), (3.01, 4.75), (3.01, 9.99), (8.05, 10.96), (9.41, -4.36)]
left = s3d.extrude("left_rear_projection", s3d.poly(LEFT_PROFILE), EMBOSS_DEPTH)
right = s3d.extrude("right_rear_projection", s3d.poly(RIGHT_PROFILE), EMBOSS_DEPTH)
center = s3d.extrude("center_rear_projection", s3d.poly(CENTER_PROFILE), EMBOSS_DEPTH)
left = s3d.transform(left, x=-PLATE_CENTER_X, y=-PLATE_CENTER_Y)
right = s3d.transform(right, x=-PLATE_CENTER_X, y=-PLATE_CENTER_Y)
center = s3d.transform(center, x=-PLATE_CENTER_X, y=-PLATE_CENTER_Y)
s3d.join(plate, left, right, center)