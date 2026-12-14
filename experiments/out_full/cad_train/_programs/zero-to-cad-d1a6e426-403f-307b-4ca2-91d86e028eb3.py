import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 10.0
HOLE_DIAMETER = 20.0
OUTER_CHAMFER = 3.0
NUM_SLOTS = 4
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
RIB_COUNT = 4
RIB_WIDTH = 8.0
RIB_HEIGHT = PLATE_THICKNESS * 0.5
RIB_RADIUS = OUTER_DIAMETER * 0.3
SLOT_RADIUS = OUTER_DIAMETER * 0.4

plate = s3d.revolve("plate", [(0, 0), (OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, PLATE_THICKNESS - OUTER_CHAMFER), (OUTER_DIAMETER / 2 - OUTER_CHAMFER, PLATE_THICKNESS), (0, PLATE_THICKNESS)])
s3d.hole(plate, HOLE_DIAMETER)
clearance = OUTER_CHAMFER / 10
slot_tool = s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * clearance)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.ring(NUM_SLOTS, SLOT_RADIUS), rz=0, z=-clearance))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT + clearance)
s3d.chamfer(rib, 0.5, angle=30)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_RADIUS, start=45), rz=0, z=-(RIB_HEIGHT + clearance) + clearance)
s3d.join(plate, ribs)