import sand3d as s3d

PLATE_WIDTH = 35.0
PLATE_HEIGHT = 25.5
CORNER_RADIUS = 3.0
PLATE_THICKNESS = 1.5
LARGE_HOLE_DIAMETER = 2.5
SMALL_HOLE_DIAMETER = 1.5
LARGE_HOLE_X = 15.12
LARGE_HOLE_Y = 10.28

plate = s3d.extrude("RoundedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=[(LARGE_HOLE_X, LARGE_HOLE_Y), (LARGE_HOLE_X, -LARGE_HOLE_Y)])
# Centres of the nine source-defined small holes in the slightly drifting vertical row (mm).
LEFT_HOLE_POINTS = [(-14.48, 10.15), (-14.49, 7.65), (-14.50, 5.15), (-14.51, 2.65), (-14.52, 0.15), (-14.52, -2.35), (-14.53, -4.85), (-14.54, -7.35), (-14.55, -9.85)]
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=LEFT_HOLE_POINTS)