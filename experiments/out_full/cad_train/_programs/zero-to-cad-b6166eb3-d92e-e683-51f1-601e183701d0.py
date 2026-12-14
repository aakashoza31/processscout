import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 40.0
BASE_THICKNESS = 6.0
STEP_LENGTH = 30.0
STEP_WIDTH = 20.0
STEP_HEIGHT = 4.0
CENTRAL_DIAMETER = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 15.0
RIB_HEIGHT = 3.0
FILLET_RADIUS = 1.0

base = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, BASE_THICKNESS)
step = s3d.extrude("Step", s3d.rect(STEP_LENGTH, STEP_WIDTH, r=FILLET_RADIUS), STEP_HEIGHT, on=base.face("top"))
rib = s3d.at(s3d.box("Rib", PLATE_LENGTH, 8.0, RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, step, rib)
s3d.hole(base, CENTRAL_DIAMETER)
mount_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
mount_y = PLATE_WIDTH / 2 - MOUNT_HOLE_OFFSET
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * mount_x, 2 * mount_y))