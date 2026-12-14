import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
CUTOUT_LENGTH = 30.0
CUTOUT_WIDTH = 20.0
CHAMFER_SIZE = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 8.0
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DIA = 8.5
RIB_HEIGHT = 2.0
RIB_WIDTH = 6.0
RIB_COUNT = 3

available_width = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET - RIB_WIDTH
rib_spacing = available_width / (RIB_COUNT - 1)
rib_corner_chamfer = CHAMFER_SIZE / 2
countersink_depth = ((COUNTERSINK_DIA - MOUNT_HOLE_DIA) / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
ribs = [s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, PLATE_LENGTH, chamfer=rib_corner_chamfer), RIB_HEIGHT), x=x, z=-RIB_HEIGHT) for x in (-rib_spacing, 0, rib_spacing)]
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(CUTOUT_LENGTH, CUTOUT_WIDTH), depth=PLATE_THICKNESS + 2 * RIB_HEIGHT, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(-PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET, -PLATE_WIDTH / 2 + MOUNT_HOLE_OFFSET), (PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET, -PLATE_WIDTH / 2 + MOUNT_HOLE_OFFSET), (-PLATE_LENGTH / 2 + MOUNT_HOLE_OFFSET, PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET), (PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET, PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET)], csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(0, CUTOUT_WIDTH / 2 + 5), (0, -CUTOUT_WIDTH / 2 - 5)])