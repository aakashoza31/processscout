import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 8.0
CORNER_CHAMFER = 2.0
CENTRAL_HOLE_DIAMETER = 30.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_COUNT = 8
SLOT_RADIUS = (PLATE_WIDTH / 2) - CORNER_CHAMFER - (SLOT_LENGTH / 2)

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 3)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, SLOT_RADIUS))
s3d.cut(plate, slots)
s3d.chamfer(plate, CORNER_CHAMFER, edges="top")