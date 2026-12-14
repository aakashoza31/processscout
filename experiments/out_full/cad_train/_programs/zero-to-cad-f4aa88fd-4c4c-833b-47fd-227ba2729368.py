import sand3d as s3d
import math
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 80.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
CENTRAL_HOLE_DIA = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
CHAMFER_SIZE = 0.5
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 1.5

plate = s3d.box("BasePlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rim_profile = s3d.rect(PLATE_WIDTH + 2 * RIB_WIDTH, PLATE_HEIGHT + 2 * RIB_WIDTH)
rim = s3d.extrude("PeripheralRib", rim_profile, RIB_THICKNESS)
rim = s3d.at(rim, z=PLATE_THICKNESS - 0.01)
rim = s3d.cut(rim, s3d.at(s3d.box("RibOpening", PLATE_WIDTH, PLATE_HEIGHT, RIB_THICKNESS + 0.02), z=PLATE_THICKNESS - 0.02))
plate = s3d.join(plate, rim)
plate = s3d.at(plate, z=0)
s3d.hole(plate, CENTRAL_HOLE_DIA)
x_offset = PLATE_WIDTH / 2 + RIB_WIDTH - MOUNT_HOLE_OFFSET
y_offset = PLATE_HEIGHT / 2 + RIB_WIDTH - MOUNT_HOLE_OFFSET
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * x_offset, 2 * y_offset))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)