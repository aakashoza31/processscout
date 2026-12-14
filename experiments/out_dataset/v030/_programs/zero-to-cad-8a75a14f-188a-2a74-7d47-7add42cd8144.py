import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 50
PLATE_THICKNESS = 5
RECESS_RADIUS = 12
RECESS_DEPTH = 2
SLOT_LENGTH = 30
SLOT_WIDTH = 4
SLOT_SPACING = 15
NUMBER_OF_SLOTS = 3
MOUNT_HOLE_RADIUS = 2.5
HOLE_SPACING_X = 20
HOLE_SPACING_Y = 20
HOLES_X = 3
HOLES_Y = 2
RIB_WIDTH = 6
RIB_HEIGHT = 3
CHAMFER_SIZE = 0.8

plate = s3d.box("Parametric plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.pocket(plate, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), on=s3d.grid(NUMBER_OF_SLOTS, 1, SLOT_SPACING))
s3d.hole(plate, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y))
rib = s3d.box("Central rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT)
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
rib = s3d.at(rib, z=PLATE_THICKNESS / 2)
s3d.join(plate, rib)