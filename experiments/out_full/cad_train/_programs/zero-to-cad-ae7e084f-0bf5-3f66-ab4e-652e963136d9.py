import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 5.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = 8.0
CENTRAL_HOLE_DIAMETER = 10.0
RIB_COUNT = 12
RIB_WIDTH = 3.0
RIB_LENGTH = 12.0
RIB_HEIGHT = 2.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5

base = s3d.cylinder("base", OUTER_DIAMETER, THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_DEPTH, r=FILLET_RADIUS), THICKNESS + 2)
slot = s3d.at(slot, z=-1)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")