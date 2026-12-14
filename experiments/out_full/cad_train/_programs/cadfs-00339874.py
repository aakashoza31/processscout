import sand3d as s3d

PLATE_LENGTH = 50.8
PLATE_WIDTH = 9.525
THICKNESS = 1.9
HOLE_DIAMETER = 2.38
HOLE_SPACING = 5.08

plate = s3d.extrude("PerforatedPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(9, 1, HOLE_SPACING))