import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
THICKNESS = 8.0
BLIND_HOLE_DIAMETER = 20.0
BLIND_HOLE_DEPTH = 6.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
SLOT_COUNT = 8
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_COUNT = 6

slot_radius = OUTER_DIAMETER / 2 - SLOT_LENGTH / 2 - CHAMFER_DISTANCE
rib_radius = OUTER_DIAMETER / 2 - RIB_WIDTH / 2 - CHAMFER_DISTANCE
base = s3d.cylinder("disk", OUTER_DIAMETER, THICKNESS - CHAMFER_DISTANCE)
upper_edge = s3d.cone("upper chamfer", OUTER_DIAMETER, CHAMFER_DISTANCE, d2=OUTER_DIAMETER - 2 * CHAMFER_DISTANCE)
s3d.join(base, s3d.at(upper_edge, z=THICKNESS - CHAMFER_DISTANCE))
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH - CHAMFER_DISTANCE, on=s3d.Frame((0, 0, THICKNESS)))
hole_bevel = s3d.cone("hole bevel", BLIND_HOLE_DIAMETER, CHAMFER_DISTANCE, d2=BLIND_HOLE_DIAMETER + 2 * CHAMFER_DISTANCE)
s3d.cut(base, s3d.at(hole_bevel, z=THICKNESS - CHAMFER_DISTANCE))
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 2 * CHAMFER_DISTANCE)
s3d.cut(base, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, slot_radius).move(z=-CHAMFER_DISTANCE)))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius, angle=360).move(z=-RIB_HEIGHT))
s3d.join(base, ribs)
