import sand3d as s3d

PLATE_LENGTH = 46.0
PLATE_WIDTH = 13.75
THICKNESS = 3.0
CORNER_RADIUS = 5.0
HOLE_SPACING = 10.0
HOLE_DIAMETER_1 = 7.3
HOLE_DIAMETER_2 = 7.45
HOLE_DIAMETER_3 = 7.6
HOLE_DIAMETER_4 = 7.75

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER_1, on=s3d.Frame((-15.28, 0, 0)))
s3d.hole(plate, HOLE_DIAMETER_2, on=s3d.Frame((-5.28, 0, 0)))
s3d.hole(plate, HOLE_DIAMETER_3, on=s3d.Frame((4.72, 0, 0)))
s3d.hole(plate, HOLE_DIAMETER_4, on=s3d.Frame((14.72, 0, 0)))