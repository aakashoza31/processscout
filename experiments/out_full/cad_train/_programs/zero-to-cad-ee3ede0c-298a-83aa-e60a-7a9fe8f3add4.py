import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
RAISED_DIAMETER = 30.0
RAISED_HEIGHT = 4.0
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_RADIUS = 25.0
SLOT_COUNT = 6
FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0

plate = s3d.box("plate", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
slot = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS)
# Six equally spaced centers on the radius; slot profiles stay parallel to X.
slot_frames = [s3d.Frame((SLOT_RADIUS, 0, 0)), s3d.Frame((SLOT_RADIUS / 2, SLOT_RADIUS * math.sqrt(3) / 2, 0)), s3d.Frame((-SLOT_RADIUS / 2, SLOT_RADIUS * math.sqrt(3) / 2, 0)), s3d.Frame((-SLOT_RADIUS, 0, 0)), s3d.Frame((-SLOT_RADIUS / 2, -SLOT_RADIUS * math.sqrt(3) / 2, 0)), s3d.Frame((SLOT_RADIUS / 2, -SLOT_RADIUS * math.sqrt(3) / 2, 0))]
s3d.cut(plate, s3d.at(slot, on=slot_frames))
s3d.fillet(plate, FILLET_RADIUS, edges="top")