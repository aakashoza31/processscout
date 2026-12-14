import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 20.0
OUTER_FILLET_RADIUS = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_DIAMETER = 8.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4
SLOT_WIDTH = 10.0
SLOT_DEPTH = 5.0
SLOT_ANGLE = 45.0

base = s3d.tube("base", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
s3d.fillet(base, OUTER_FILLET_RADIUS, edges="all")
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, OUTER_DIAMETER / 2 - MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.cylinder("rib", RIB_DIAMETER, RIB_HEIGHT), on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2 + RIB_HEIGHT / 2))
s3d.join(base, ribs)
slot = s3d.box("slot", SLOT_WIDTH, THICKNESS, SLOT_DEPTH + 2.0)
slot = s3d.at(slot, x=INNER_DIAMETER / 2 + SLOT_DEPTH / 2 + math.sin(math.radians(SLOT_ANGLE)) * (SLOT_DEPTH + 2.0) / 2, y=-math.cos(math.radians(SLOT_ANGLE)) * (SLOT_DEPTH + 2.0) / 2, z=0, ry=90, rz=SLOT_ANGLE)
s3d.cut(base, slot)