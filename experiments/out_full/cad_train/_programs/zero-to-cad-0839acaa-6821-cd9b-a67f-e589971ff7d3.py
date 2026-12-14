import sand3d as s3d
import math

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
BORE_DIAMETER = 20.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 12.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_OFFSET = 20.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=CORNER_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=45)
under = s3d.box("underside plate", BASE_LENGTH - 2 * RIB_THICKNESS, BASE_WIDTH - 2 * RIB_THICKNESS, RIB_HEIGHT)
s3d.at(under, z=-RIB_HEIGHT)
s3d.join(base, under)
long_ribs = s3d.at(s3d.box("long rib", BASE_LENGTH - 2 * RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=[s3d.Frame((0, BASE_WIDTH / 2 - RIB_THICKNESS / 2, -RIB_HEIGHT)), s3d.Frame((0, -(BASE_WIDTH / 2 - RIB_THICKNESS / 2), -RIB_HEIGHT))])
s3d.join(base, long_ribs)
side_ribs = s3d.at(s3d.box("side rib", RIB_THICKNESS, BASE_WIDTH - 2 * RIB_THICKNESS, RIB_HEIGHT), on=[s3d.Frame((BASE_LENGTH / 2 - RIB_THICKNESS / 2, 0, -RIB_HEIGHT)), s3d.Frame((-(BASE_LENGTH / 2 - RIB_THICKNESS / 2), 0, -RIB_HEIGHT))])
s3d.join(base, side_ribs)
s3d.hole(base, BORE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET), csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, BASE_THICKNESS + 0.0001), on=[s3d.Frame((0, SLOT_OFFSET, 0)), s3d.Frame((0, -SLOT_OFFSET, 0))], z=0)
s3d.cut(base, slots)