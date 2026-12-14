import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 6.0
HOLE_DIAMETER = 20.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_COUNT = 8
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 30.0

plate = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 2 * THICKNESS)
slots = s3d.at(slots, z=THICKNESS / 2, on=s3d.ring(SLOT_COUNT, OUTER_DIAMETER / 2 - SLOT_LENGTH / 2 - CHAMFER_DISTANCE))
s3d.cut(plate, slots)