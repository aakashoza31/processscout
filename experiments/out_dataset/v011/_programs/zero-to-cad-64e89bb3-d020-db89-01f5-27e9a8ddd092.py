import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
RING_WIDTH = 15.0
PILOT_HOLE_DIAMETER = 5.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 3.0
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_COUNT = 5
CHAMFER_SIZE = 0.8

ring = s3d.tube("base_ring", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, RING_WIDTH)
groove = s3d.at(s3d.cylinder("groove_cutter", 2 * (OUTER_RADIUS - GROOVE_DEPTH), GROOVE_WIDTH), z=(RING_WIDTH - GROOVE_WIDTH) / 2)
s3d.cut(ring, groove)
hole_frames = s3d.ring(CLEARANCE_HOLE_COUNT, OUTER_RADIUS - (OUTER_RADIUS - INNER_RADIUS) / 2 - 2.0)
s3d.hole(ring, CLEARANCE_HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(ring, CHAMFER_SIZE, edges="top")