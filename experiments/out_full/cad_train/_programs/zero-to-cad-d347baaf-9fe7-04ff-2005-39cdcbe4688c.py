import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
INITIAL_THICKNESS = 10.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 0.75
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
EDGE_CHAMFER = 0.5
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 3.0
EDGE_RIB_HEIGHT = 2.0
EDGE_RIB_THICKNESS = 1.5

hole_depth = INITIAL_THICKNESS - 2 * WALL_THICKNESS - 0.5
cavity_length = PLATE_LENGTH - 2 * WALL_THICKNESS
cavity_width = PLATE_WIDTH - 2 * WALL_THICKNESS
cavity_height = INITIAL_THICKNESS - 2 * WALL_THICKNESS
cutter_extra = WALL_THICKNESS + 1.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, INITIAL_THICKNESS)
cavity = s3d.at(s3d.box("cavity", cavity_length, cavity_width, cavity_height), z=WALL_THICKNESS)
s3d.cut(plate, cavity)
s3d.hole(plate, HOLE_DIAMETER, depth=hole_depth)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH + cutter_extra, on=plate.face("top"))
s3d.chamfer(plate, EDGE_CHAMFER, angle=1.0)
