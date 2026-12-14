import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 50
PLATE_THICKNESS = 8
POCKET_LENGTH = 60
POCKET_WIDTH = 30
POCKET_DEPTH = 4
FILLET_RADIUS = 2
CHAMFER_SIZE = 1
HOLE_DIAMETER = 3
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 15
RIB_WIDTH = 5
RIB_HEIGHT = 2

plate = s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=FILLET_RADIUS), depth=POCKET_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=0))

rib = s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
rib_other = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(plate, rib, rib_other)