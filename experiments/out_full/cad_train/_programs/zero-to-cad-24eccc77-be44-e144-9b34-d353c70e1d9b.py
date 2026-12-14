import sand3d as s3d
OUTER_D = 80
WALL_THK = 1
INNER_D = OUTER_D - 2 * WALL_THK
SPACER_THK = 5
CENTER_HOLE_D = 20
KEYWAY_WIDTH = 5
KEYWAY_DEPTH = WALL_THK
RIB_WIDTH = 8
RIB_DEPTH = 4
RIB_COUNT = 8
MID_RADIUS = (INNER_D / 2 + OUTER_D / 2) / 2
ring = s3d.extrude("Ring", s3d.circle(OUTER_D), SPACER_THK)
s3d.hole(ring, INNER_D)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, SPACER_THK), x=OUTER_D / 2 - KEYWAY_DEPTH / 2)
s3d.cut(ring, keyway)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, SPACER_THK), on=s3d.ring(RIB_COUNT, MID_RADIUS))
s3d.join(ring, ribs)