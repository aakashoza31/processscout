import sand3d as s3d

PLATE_WIDTH = 370.0
PLATE_HEIGHT = 150.0
PLATE_THICKNESS = 20.0
HOLE_DIAMETER = 10.0
HOLE_SPACING = 74.0
GROOVE_HEIGHT = 5.0
GROOVE_DEPTH = 5.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_THICKNESS), PLATE_HEIGHT)
front = s3d.Frame((0, 10, 0), normal=(0, 1, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.grid(4, 1, HOLE_SPACING, on=front).move(x=-111.0, z=137.5))
groove = s3d.extrude("groove tool", s3d.rect(PLATE_WIDTH, GROOVE_HEIGHT), GROOVE_DEPTH)
groove = s3d.at(groove, x=0, y=7.5, z=7.5, rx=90)
s3d.cut(plate, groove)