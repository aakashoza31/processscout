import sand3d as s3d

OVAL_WIDTH = 80.0
OVAL_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 6.0
SLOT_OFFSET = 20.0
CENTRAL_HOLE_DIA = 12.0
CENTRAL_HOLE_DEPTH = 5.0
PATTERN_HOLE_DIA = 4.0
PATTERN_HOLE_DEPTH = 3.0
PATTERN_RADIUS = 20.0
PATTERN_COUNT = 6
CHAMFER_SIZE = 0.8

plate = s3d.extrude("oval_plate", s3d.ellipse(OVAL_WIDTH, OVAL_HEIGHT), PLATE_THICKNESS)
slots = s3d.extrude("slots", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_SIZE, both=True)
slots = s3d.at(slots, x=-SLOT_OFFSET, z=PLATE_THICKNESS / 2)
slot_right = s3d.at(s3d.copy(slots), x=SLOT_OFFSET)
s3d.cut(plate, slots, slot_right)
s3d.chamfer(plate, CHAMFER_SIZE, edges="all", angle=10.0)
s3d.hole(plate, CENTRAL_HOLE_DIA, depth=CENTRAL_HOLE_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS)))
s3d.hole(plate, PATTERN_HOLE_DIA, depth=PATTERN_HOLE_DEPTH, on=s3d.ring(PATTERN_COUNT, PATTERN_RADIUS).offset(PLATE_THICKNESS))