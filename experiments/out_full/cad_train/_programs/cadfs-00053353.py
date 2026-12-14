import sand3d as s3d

PLATE_WIDTH = 101.6
PLATE_HEIGHT = 50.8
CORNER_RADIUS = 5.0
THICKNESS = 2.032
SMALL_HOLE_DIAMETER = 6.35
LARGE_HOLE_DIAMETER = 12.7

# Hole centers are source sketch coordinates translated by the plate center.
SMALL_HOLE_CENTERS = [(-39.02, 1.36), (-21.94, 1.36), (-4.33, 1.36)]
LARGE_HOLE_CENTER = (23.46, 1.41)

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=SMALL_HOLE_CENTERS)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=LARGE_HOLE_CENTER)