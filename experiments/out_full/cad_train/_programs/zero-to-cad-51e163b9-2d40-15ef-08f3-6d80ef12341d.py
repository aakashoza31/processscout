import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
CENTRAL_HOLE_DIAMETER = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
NUM_SLOTS = 6
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.5

plate = s3d.cylinder("parametric_disk", OUTER_DIAMETER, BASE_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top bottom", angle=30)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 2 * WALL_THICKNESS)
slot_tool = s3d.at(slot_tool, x=OUTER_DIAMETER / 2 - SLOT_LENGTH / 2, z=BASE_THICKNESS - 2 * WALL_THICKNESS)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(NUM_SLOTS, OUTER_DIAMETER / 2 - SLOT_LENGTH / 2)))