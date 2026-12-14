import sand3d as s3d

SPACING = 25.4
PLATE_WIDTH = 127
PLATE_HEIGHT = 101.6
PLATE_THICKNESS = 1.5875
HOLE_RADIUS = 6.35

plate = s3d.extrude("PerforatedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(5, 5, SPACING, SPACING))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(6, 4, SPACING, SPACING))