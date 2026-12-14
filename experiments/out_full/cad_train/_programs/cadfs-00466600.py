import sand3d as s3d

OUTER_DIAMETER = 22.0
INNER_RADIUS = 9.25
RING_HEIGHT = 10.0
CUT_WIDTH = 20.0
CUT_DEPTH = 6.0
CHAMFER_WIDTH = 1.0

ring = s3d.tube("Outer ring", OUTER_DIAMETER, INNER_RADIUS * 2, RING_HEIGHT)
cut = s3d.box("Upper rectangular cut", CUT_WIDTH, OUTER_DIAMETER * 3.0, CUT_DEPTH)
cut = s3d.at(cut, z=RING_HEIGHT - CUT_DEPTH)
s3d.cut(ring, cut)
s3d.chamfer(ring, CHAMFER_WIDTH, edges="top bottom")