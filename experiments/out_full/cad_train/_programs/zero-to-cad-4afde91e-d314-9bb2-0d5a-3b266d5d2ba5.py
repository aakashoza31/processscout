import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
EDGE_RING_WIDTH = 5.0
EDGE_RING_HEIGHT = 5.0
PIN_DIAMETER = 5.0
PIN_HEIGHT = 20.0
PIN_PITCH = 10.0
PINS_X = 6
PINS_Y = 6
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNTERBORE_DIAMETER = 8.0
MOUNT_HOLE_COUNTERBORE_DEPTH = 3.0
CHAMFER_DISTANCE = 1.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 5.0
FILLET_DISTANCE = 0.5
MOUNT_HOLE_OFFSET = 10.0

base = s3d.extrude("base", s3d.poly([
    (-BASE_LENGTH / 2, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2, -BASE_WIDTH / 2),
    (BASE_LENGTH / 2, BASE_WIDTH / 2),
    (NOTCH_WIDTH / 2, BASE_WIDTH / 2),
    (NOTCH_WIDTH / 2, BASE_WIDTH / 2 - NOTCH_DEPTH),
    (-NOTCH_WIDTH / 2, BASE_WIDTH / 2 - NOTCH_DEPTH),
    (-NOTCH_WIDTH / 2, BASE_WIDTH / 2),
    (-BASE_LENGTH / 2, BASE_WIDTH / 2),
]), BASE_THICKNESS)
outer_length = BASE_LENGTH + 2 * EDGE_RING_WIDTH
ring_top = BASE_THICKNESS + EDGE_RING_HEIGHT
front = s3d.at(s3d.box("front rim", outer_length, EDGE_RING_WIDTH, ring_top), y=-(BASE_WIDTH / 2 + EDGE_RING_WIDTH / 2))
back = s3d.at(s3d.box("back rim", outer_length, EDGE_RING_WIDTH, ring_top), y=BASE_WIDTH / 2 + EDGE_RING_WIDTH / 2)
left = s3d.at(s3d.box("left rim", EDGE_RING_WIDTH, BASE_WIDTH, ring_top), x=-(BASE_LENGTH / 2 + EDGE_RING_WIDTH / 2))
right = s3d.at(s3d.box("right rim", EDGE_RING_WIDTH, BASE_WIDTH, ring_top), x=BASE_LENGTH / 2 + EDGE_RING_WIDTH / 2)
s3d.join(base, front, back, left, right)
pins = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, PIN_HEIGHT), on=s3d.grid(PINS_X, PINS_Y, PIN_PITCH, PIN_PITCH))
s3d.join(base, pins)
mounts = s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=mounts, cbore=(MOUNT_HOLE_COUNTERBORE_DIAMETER, MOUNT_HOLE_COUNTERBORE_DEPTH))
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)
