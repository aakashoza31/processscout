import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 20.0
THICKNESS = 5.0
SLOT_WIDTH = 2.0
SLOT_MARGIN = 3.0
SLOT_COUNT = 12
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_RADIUS = 30.0

plate = s3d.cylinder("Plate", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
slot_center_radius = (INNER_DIAMETER + OUTER_DIAMETER) / 4
slot_length = OUTER_DIAMETER / 2 - INNER_DIAMETER / 2 - 2 * SLOT_MARGIN
slot = s3d.at(s3d.box("slot", slot_length, SLOT_WIDTH, THICKNESS + 2 * EDGE_CHAMFER), z=-EDGE_CHAMFER)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, slot_center_radius))
s3d.cut(plate, slots)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_RADIUS, start=45))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top")