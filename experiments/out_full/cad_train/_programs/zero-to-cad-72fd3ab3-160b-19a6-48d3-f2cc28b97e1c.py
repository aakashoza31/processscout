import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 10.0
SHOULDER_RADIUS = 12.0
SHOULDER_HEIGHT = 8.0
INSERT_DIAMETER = 10.0
INSERT_DEPTH = 8.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
CHAMFER_SIZE = 1.0

FIRST_RIB_LENGTH = BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET_X
SECOND_RIB_LENGTH = BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET_Y

base = s3d.extrude("ParametricPart", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
s3d.hole(base, INSERT_DIAMETER, depth=INSERT_DEPTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_HOLE_OFFSET_X, BASE_LENGTH - 2 * MOUNT_HOLE_OFFSET_Y))
first_rib = s3d.extrude("LengthwiseRib", s3d.rect(FIRST_RIB_LENGTH, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT, on=base.face("top"))
s3d.join(base, first_rib)
second_rib = s3d.extrude("CrosswiseRib", s3d.rect(RIB_WIDTH, SECOND_RIB_LENGTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT, on=base.face("top").offset(RIB_HEIGHT))
s3d.join(base, second_rib)