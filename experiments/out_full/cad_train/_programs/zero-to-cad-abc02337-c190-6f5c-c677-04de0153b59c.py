import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 6.0
SLOT_COUNT = 6
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_OFFSET_RADIUS = 30.0
CHAMFER_DISTANCE = 1.0

plate = s3d.cylinder("plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
slots = s3d.extrude("slot cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE)
slots = s3d.at(slots, on=s3d.ring(SLOT_COUNT, SLOT_OFFSET_RADIUS), z=-CHAMFER_DISTANCE)
s3d.cut(plate, slots)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)
s3d.chamfer(plate, CHAMFER_DISTANCE / 2, edges="cut", angle=30)