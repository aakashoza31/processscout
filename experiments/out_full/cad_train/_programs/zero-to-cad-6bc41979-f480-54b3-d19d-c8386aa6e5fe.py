import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 15.0
CHAMFER_OUTER = 2.0
CHAMFER_INNER = 1.0
HOLE_DIAMETER = 6.0
NUM_HOLES = 6
KEYSLOT_WIDTH = 5.0
KEYSLOT_LENGTH = 12.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_COUNT = 4
CENTRAL_POCKET_DIA = 20.0
CENTRAL_POCKET_DEPTH = 8.0
EDGE_FILLET = 0.8

ring = s3d.cylinder("ring", OUTER_DIAMETER, THICKNESS)
s3d.chamfer(ring, CHAMFER_OUTER, edges="top bottom")
s3d.hole(ring, INNER_DIAMETER)
bridge = s3d.box("key_bridge", KEYSLOT_LENGTH, KEYSLOT_WIDTH, THICKNESS)
s3d.join(ring, bridge)
s3d.chamfer(ring, CHAMFER_INNER, edges="top bottom")
s3d.hole(ring, HOLE_DIAMETER, on=s3d.ring(NUM_HOLES, (INNER_DIAMETER + OUTER_DIAMETER) / 4))
s3d.pocket(ring, s3d.circle(CENTRAL_POCKET_DIA), depth=CENTRAL_POCKET_DEPTH, on=ring.face("bottom"))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, THICKNESS / 2), z=THICKNESS / 2, on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2 + RIB_THICKNESS / 2))
s3d.join(ring, ribs)
s3d.fillet(ring, EDGE_FILLET, edges="all")