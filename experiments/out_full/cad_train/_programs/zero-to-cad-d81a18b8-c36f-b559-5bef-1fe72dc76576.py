import sand3d as s3d
import math

OUTER_DIA = 80.0
INNER_DIA = 30.0
THICKNESS = 10.0
HEX_FLAT = 15.0
HEX_DEPTH = 6.0
GROOVE_RADIUS = OUTER_DIA / 2 - 5.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 2.0
CHAMFER = 0.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_DISTANCE = 60.0
SLOT_WIDTH = 2.0

plate = s3d.cylinder("Plate", OUTER_DIA, THICKNESS)
s3d.hole(plate, INNER_DIA)
groove = s3d.tube("Groove cutter", 2 * GROOVE_RADIUS, 2 * (GROOVE_RADIUS - GROOVE_WIDTH), GROOVE_DEPTH)
s3d.at(groove, z=THICKNESS - GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_DISTANCE / 2, MOUNT_HOLE_DISTANCE / 2))
slot = s3d.box("Slot cutter", OUTER_DIA - INNER_DIA, SLOT_WIDTH, THICKNESS + 2 * CHAMFER)
s3d.at(slot, z=-CHAMFER)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER)