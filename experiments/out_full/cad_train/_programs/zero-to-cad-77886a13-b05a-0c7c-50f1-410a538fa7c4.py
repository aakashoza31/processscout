import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 12.0
V_GROOVE_WIDTH = 12.0
V_GROOVE_DEPTH = 6.0
HOLE_DIAMETER = 6.0
HOLE_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = 8.0
EDGE_CHAMFER = 0.75

plate = s3d.box("result", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom", angle=45)
groove_profile = s3d.poly([(-V_GROOVE_WIDTH / 2, 0), (0, -V_GROOVE_DEPTH), (V_GROOVE_WIDTH / 2, 0)])
groove = s3d.at(s3d.extrude("v_groove", groove_profile, V_GROOVE_DEPTH + EDGE_CHAMFER), z=BLOCK_HEIGHT - V_GROOVE_DEPTH)
s3d.cut(plate, groove)
s3d.hole(plate, HOLE_DIAMETER, on=(-BLOCK_LENGTH / 4, 0))
s3d.chamfer(plate, HOLE_CHAMFER, edges="top")
mounts = s3d.grid(2, 2, BLOCK_LENGTH - 2 * MOUNT_HOLE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=mounts)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")