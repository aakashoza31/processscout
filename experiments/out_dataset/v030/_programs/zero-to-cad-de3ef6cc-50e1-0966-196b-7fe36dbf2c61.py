import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 50.0
RING_HEIGHT = 12.0
PILOT_HOLE_DIAMETER = 8.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 3.0
KEYWAY_OFFSET_ANGLE = 0.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0

ring = s3d.extrude("ring", s3d.circle(OUTER_DIAMETER), RING_HEIGHT)
s3d.hole(ring, INNER_DIAMETER)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=INNER_DIAMETER / 2 + RIB_THICKNESS / 2)
s3d.join(ring, rib)
keyway = s3d.at(s3d.box("keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, RING_HEIGHT + 2), x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=-1)
s3d.cut(ring, keyway)
s3d.chamfer(ring, CHAMFER_DISTANCE, edges="keyway.side")