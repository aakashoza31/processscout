import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
RING_THICKNESS = 10.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 6.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 6.0
KEYWAY_COUNT = 8
CHAMFER_SIZE = 0.5

ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), RING_THICKNESS)
s3d.hole(ring, INNER_RADIUS * 2)
keyway = s3d.extrude("Keyway cutter", s3d.rect(KEYWAY_WIDTH, RING_THICKNESS), KEYWAY_DEPTH)
keyways = s3d.at(keyway, on=s3d.ring(KEYWAY_COUNT, OUTER_RADIUS - KEYWAY_DEPTH / 2))
s3d.cut(ring, keyways)
s3d.chamfer(ring, CHAMFER_SIZE, edges="cut")