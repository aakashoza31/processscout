import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
BLOCK_HEIGHT = 30.0
CHAMFER_DIST = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 4

plate = s3d.cylinder("plate", 2 * OUTER_RADIUS, BLOCK_HEIGHT)
s3d.hole(plate, 2 * INNER_RADIUS)
groove = s3d.tube("groove cutter", 2 * (INNER_RADIUS + GROOVE_WIDTH), 2 * INNER_RADIUS, GROOVE_DEPTH)
groove = s3d.at(groove, z=(BLOCK_HEIGHT - GROOVE_DEPTH) / 2)
s3d.cut(plate, groove)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
s3d.chamfer(plate, CHAMFER_DIST, edges="top")