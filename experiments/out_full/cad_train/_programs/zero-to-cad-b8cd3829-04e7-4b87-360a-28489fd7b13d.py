import sand3d as s3d

PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 5
HOLE_RADIUS = 3
GRID_SPACING_X = 30
GRID_SPACING_Y = 30
RECESS_RADIUS = 10
RECESS_DEPTH = 2
SLOT_LENGTH = 40
SLOT_WIDTH = 8
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 2

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(3, 3, GRID_SPACING_X, GRID_SPACING_Y))
s3d.pocket(plate, s3d.circle(2 * RECESS_RADIUS), depth=RECESS_DEPTH, on=plate.face("top"))
s3d.cut(plate, s3d.at(s3d.extrude("slot", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + RECESS_DEPTH), z=-RECESS_DEPTH))
s3d.chamfer(plate, CHAMFER_SIZE, edges="all", angle=25)