import sand3d as s3d

OUTER_DIAM = 80.0
INNER_DIAM = 50.0
RING_HEIGHT = 8.0
DOME_RAD = 12.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_COUNT = 6
MOUNT_HOLE_RADIUS = 30.0
CHAMFER_SZ = 0.8
FILLET_RAD = 1.0

ring = s3d.extrude("Result", s3d.circle(OUTER_DIAM), RING_HEIGHT)
s3d.hole(ring, INNER_DIAM)
s3d.pocket(ring, s3d.circle(INNER_DIAM + GROOVE_WIDTH), depth=GROOVE_DEPTH, on=ring.face("top").offset(-RING_HEIGHT / 2 + GROOVE_DEPTH / 2))
s3d.hole(ring, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.chamfer(ring, CHAMFER_SZ, edges="top")