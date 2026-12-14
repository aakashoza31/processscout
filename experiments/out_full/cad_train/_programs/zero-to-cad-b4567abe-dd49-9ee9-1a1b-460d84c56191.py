import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 8.0
INNER_DIAMETER = 30.0
COUNTERBORE_DIAMETER = 45.0
COUNTERBORE_DEPTH = 5.0
OUTER_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 7.5
MOUNT_HOLE_RADIUS = 20.0
NUM_MOUNTS = 4
SLOT_COUNT = 6
SLOT_LENGTH = 12.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = 2.0
CLEARANCE_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_RADIUS = 35.0
CLEARANCE_HOLE_COUNT = 8

plate = s3d.cylinder("base", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top", angle=45)
s3d.chamfer(plate, OUTER_CHAMFER, edges="bottom", angle=45)
# Six equally spaced positions on the slot pitch circle; all slots remain parallel to Y.
SLOT_FRAMES = [s3d.Frame((33, 0, 0)), s3d.Frame((16.5, 28.58, 0)), s3d.Frame((-16.5, 28.58, 0)), s3d.Frame((-33, 0, 0)), s3d.Frame((-16.5, -28.58, 0)), s3d.Frame((16.5, -28.58, 0))]
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH)
slots = s3d.at(slots, z=PLATE_THICKNESS - SLOT_DEPTH, on=SLOT_FRAMES)
s3d.cut(plate, slots)
s3d.hole(plate, INNER_DIAMETER, depth=PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH + OUTER_CHAMFER), on=s3d.Frame().turn(rx=180))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(NUM_MOUNTS, MOUNT_HOLE_RADIUS))
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(CLEARANCE_HOLE_COUNT, CLEARANCE_HOLE_RADIUS))