import sand3d as s3d

PLATE_WIDTH = 139.7
PLATE_THICKNESS = 19.05
PLATE_LENGTH = 635.0
CORNER_RADIUS = 5.08
HOLE_DIAMETER = 6.35
HOLE_DEPTH = 25.4

plate = s3d.extrude("RoundedPlate", s3d.rect(PLATE_WIDTH, PLATE_THICKNESS, r=CORNER_RADIUS), PLATE_LENGTH)
hole_face = s3d.Frame((12.7, PLATE_THICKNESS / 2, 352.425), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 38.1, 450.85, on=hole_face))