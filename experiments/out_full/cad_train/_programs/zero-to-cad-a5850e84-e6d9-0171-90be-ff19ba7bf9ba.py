import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
SPRUE_DIAMETER = 12.0
RUNNER_DIAMETER = 6.0
VENT_WIDTH = 8.0
VENT_HEIGHT = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_EDGE_DISTANCE = 5.0
CHAMFER_SIZE = 1.0

block = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
sprue = s3d.revolve("sprue transition", [(0, -BLOCK_HEIGHT / 2 - CHAMFER_SIZE), (RUNNER_DIAMETER / 2, -BLOCK_HEIGHT / 2 - CHAMFER_SIZE), (SPRUE_DIAMETER / 2, BLOCK_HEIGHT / 2 + CHAMFER_SIZE), (0, BLOCK_HEIGHT / 2 + CHAMFER_SIZE)])
sprue = s3d.at(sprue, rx=90)
s3d.cut(block, sprue)
vent_cutter = s3d.box("vent cutter", VENT_WIDTH + CHAMFER_SIZE * 2, VENT_HEIGHT, BLOCK_HEIGHT + CHAMFER_SIZE * 2)
vent_cutter = s3d.at(vent_cutter, x=BLOCK_LENGTH / 2 - VENT_WIDTH / 2)
s3d.cut(block, vent_cutter)
px = BLOCK_LENGTH / 2 - MOUNT_EDGE_DISTANCE - MOUNT_HOLE_DIAMETER / 2
py = BLOCK_WIDTH / 2 - MOUNT_EDGE_DISTANCE - MOUNT_HOLE_DIAMETER / 2
s3d.hole(block, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * px, 2 * py))
s3d.chamfer(block, CHAMFER_SIZE, edges="side", angle=30)
