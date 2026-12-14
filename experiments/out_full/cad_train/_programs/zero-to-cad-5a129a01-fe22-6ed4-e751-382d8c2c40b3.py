import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET_Y = 0.0
CENTRAL_POCKET_DIAMETER = 20.0
CENTRAL_POCKET_DEPTH = 4.0
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(CENTRAL_POCKET_DIAMETER), depth=CENTRAL_POCKET_DEPTH, on=plate.face("top"))
slot_tool = s3d.extrude("Transverse slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 0.1)
s3d.cut(plate, s3d.at(slot_tool, y=SLOT_OFFSET_Y))
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_OFFSET - PLATE_LENGTH / 2, HOLE_OFFSET - PLATE_WIDTH / 2))
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom")