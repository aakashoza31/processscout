import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 8.0
EDGE_RADIUS = 4.0
SPLIT_GAP = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
WEB_THICKNESS = 1.0

plate = s3d.extrude("SplitGearHousingPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top")
split = s3d.at(s3d.box("split cutter", SPLIT_GAP, PLATE_WIDTH + 2, PLATE_THICKNESS - 2 * WEB_THICKNESS), z=WEB_THICKNESS)
s3d.chamfer(split, CHAMFER_SIZE)
s3d.cut(plate, split)
mount_dx = PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET
mount_dy = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, mount_dx, mount_dy))