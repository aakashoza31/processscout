import sand3d as s3d
import math
OUTER_DIA = 60.0
INNER_DIA = 20.0
PULLEY_WIDTH = 20.0
HUB_LENGTH = 15.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.5
PILOT_HOLE_DIA = 9.0
SPLIT_RING_THICKNESS = 3.0
SPLIT_RING_GAP_ANGLE = 30.0
SPLIT_RING_CLEARANCE = 2.0
FILLET = 1.0
OUTER_R = OUTER_DIA / 2
RING_RADIUS = OUTER_R + SPLIT_RING_CLEARANCE
RING_BOTTOM = PULLEY_WIDTH - SPLIT_RING_THICKNESS / 2
body = s3d.cylinder("Pulley body", OUTER_DIA, PULLEY_WIDTH)
s3d.hole(body, PILOT_HOLE_DIA)
bore = s3d.cylinder("Hub bore cutter", INNER_DIA, HUB_LENGTH)
s3d.at(bore, z=(PULLEY_WIDTH-HUB_LENGTH)/2)
s3d.cut(body, bore)
groove = s3d.box("Side groove cutter", GROOVE_DEPTH, GROOVE_WIDTH, GROOVE_DEPTH)
s3d.at(groove, x=OUTER_R-GROOVE_DEPTH/2, z=(PULLEY_WIDTH-GROOVE_DEPTH)/2)
s3d.cut(body, groove)
s3d.soften(body, FILLET)
ring = s3d.cylinder("Split ring", RING_RADIUS*2, SPLIT_RING_THICKNESS)
s3d.at(ring, z=RING_BOTTOM)
slot = s3d.box("Split ring slot cutter", RING_RADIUS*2, SPLIT_RING_THICKNESS*2, SPLIT_RING_THICKNESS*2)
s3d.at(slot, z=RING_BOTTOM)
s3d.transform(slot, rz=SPLIT_RING_GAP_ANGLE/2)
s3d.cut(ring, slot)
s3d.join(body, ring)