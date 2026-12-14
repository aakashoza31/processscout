import sand3d as s3d

OUTER_RADIUS = 50.0
PLATE_DEPTH = 3.0
HOLE_RADIUS = 7.5
HOLE_CENTER_X = 38.57
HOLE_CENTER_Y = 9.55

plate = s3d.extrude("QuarterPlate", s3d.poly([(0, 0), (OUTER_RADIUS, 0), s3d.arc((0, 0), OUTER_RADIUS, start=0, end=90), (0, OUTER_RADIUS)]), PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X, HOLE_CENTER_Y))