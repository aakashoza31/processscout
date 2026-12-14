import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
FILLET_RADIUS = 3.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
RIB_WIDTH = 3.0
RIB_HEIGHT = 5.0
RIB_SPACING_X = 12.0
RIB_SPACING_Y = 12.0
RIB_COUNT_X = 5
RIB_COUNT_Y = 4
EDGE_CLEARANCE = 5.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("base_plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.pocket(plate, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=plate.face("top"))
x_rib = s3d.box("x_rib", RIB_WIDTH, PLATE_WIDTH - 2 * EDGE_CLEARANCE, RIB_HEIGHT)
s3d.chamfer(x_rib, CHAMFER_SIZE, angle=45)
x_ribs = s3d.at(x_rib, on=s3d.grid(RIB_COUNT_X, 1, RIB_SPACING_X), z=PLATE_THICKNESS)
y_rib = s3d.box("y_rib", PLATE_LENGTH - 2 * EDGE_CLEARANCE, RIB_WIDTH, RIB_HEIGHT)
s3d.chamfer(y_rib, CHAMFER_SIZE, angle=45)
y_ribs = s3d.at(y_rib, on=s3d.grid(1, RIB_COUNT_Y, 0, RIB_SPACING_Y), z=PLATE_THICKNESS)
s3d.join(plate, x_ribs, y_ribs)