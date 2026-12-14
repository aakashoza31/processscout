import sand3d as s3d

LENGTH = 70.0
WIDTH = 30.0
THICKNESS = 6.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 3.0
HOLE_DIAMETER = 5.5
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=THICKNESS, on=plate.face("bottom"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(plate, FILLET_RADIUS, edges="top")
rib_count = int(LENGTH // RIB_SPACING) + 1
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, WIDTH - 4.0, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=THICKNESS)
s3d.join(plate, ribs)