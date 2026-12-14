import sand3d as s3d

MAX_DIM = 100.0
ARM_LENGTH = 0.45 * MAX_DIM
ARM_WIDTH = 0.12 * MAX_DIM
RIB_WIDTH = 0.15 * MAX_DIM
THICKNESS = 0.08 * MAX_DIM
RIB_HEIGHT = 0.04 * MAX_DIM
POCKET_RADIUS = 0.06 * MAX_DIM
POCKET_DEPTH = 0.04 * MAX_DIM
POCKET_MARGIN = 0.02 * MAX_DIM
MOUNT_HOLE_DIAMETER = 0.025 * MAX_DIM
MOUNT_HOLE_OFFSET = 0.20 * MAX_DIM
CHAMFER_SIZE = 0.005 * MAX_DIM

body = s3d.extrude("cross_body", s3d.rect(ARM_LENGTH, ARM_WIDTH), THICKNESS)
s3d.join(body, s3d.extrude("vertical_arm", s3d.rect(ARM_WIDTH, ARM_LENGTH), THICKNESS))
s3d.join(body, s3d.at(s3d.extrude("central_rib", s3d.rect(RIB_WIDTH, RIB_WIDTH), RIB_HEIGHT), z=THICKNESS))
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, start=45, angle=90))
s3d.chamfer(body, CHAMFER_SIZE)