import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 6.0
POCKET_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_X = 25.0
MOUNT_HOLE_OFFSET_Y = 20.0
THREADED_HOLE_DIAMETER = 5.0
THREADED_HOLE_DEPTH = 8.0
SLOT_LENGTH = 25.0
SLOT_WIDTH = 5.0
RIB_LENGTH = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
OUTER_CHAMFER = 1.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, OUTER_CHAMFER, edges="bottom")
pocket_profile = s3d.rect(POCKET_LENGTH, POCKET_WIDTH, r=POCKET_FILLET_RADIUS)
pocket = s3d.extrude("Pocket cutter", pocket_profile, POCKET_DEPTH)
s3d.cut(plate, pocket)
s3d.hole(plate, THREADED_HOLE_DIAMETER, depth=THREADED_HOLE_DEPTH)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET_X, 2 * MOUNT_HOLE_OFFSET_Y))
slots = s3d.extrude("Side slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS * 3)
slots = s3d.at(slots, z=-PLATE_THICKNESS, y=PLATE_WIDTH / 2 - SLOT_WIDTH / 2)
other_slot = s3d.transform(s3d.copy(slots), mirror="y")
s3d.cut(plate, slots, other_slot)
rib = s3d.at(s3d.box("Top rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
