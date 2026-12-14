import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 12.0
RUNNER_WIDTH = 20.0
RUNNER_DEPTH = 5.0
V_ANGLE = 60.0
DRAFT_ANGLE = 5.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 6.0
EDGE_CHAMFER = 0.8

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_HEIGHT)
s3d.chamfer(base, EDGE_CHAMFER, edges="top")
# The longitudinal groove is a triangular prism cut through the base.
groove = s3d.extrude("V groove", s3d.poly([(-RUNNER_WIDTH / 2, 0), (0, -RUNNER_DEPTH), (RUNNER_WIDTH / 2, 0)]), BASE_HEIGHT + 2 * EDGE_CHAMFER, both=True)
groove = s3d.at(groove, z=BASE_HEIGHT / 2)
s3d.cut(base, groove)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET))