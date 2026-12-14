import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
FILLET_RADIUS = 4.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 15.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 24.0
RIB_DEPTH = -4.0

plate = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="top")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, abs(RIB_DEPTH)), z=THICKNESS + RIB_DEPTH)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DIST, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))