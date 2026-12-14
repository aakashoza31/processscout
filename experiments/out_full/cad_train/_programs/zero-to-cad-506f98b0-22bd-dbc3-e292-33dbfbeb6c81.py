import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
SHOULDER_LENGTH = 30.0
SHOULDER_WIDTH = 30.0
SHOULDER_HEIGHT = 30.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 10.0
CHAMFER_DISTANCE = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 50.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0

base = s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(base, CHAMFER_DISTANCE)
shoulder_x = (BLOCK_LENGTH - SHOULDER_LENGTH) / 2
shoulder = s3d.at(s3d.box("Shoulder", SHOULDER_LENGTH, SHOULDER_WIDTH, SHOULDER_HEIGHT), x=shoulder_x, z=BLOCK_HEIGHT)
s3d.pocket(shoulder, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=shoulder.face("top").move(x=shoulder_x))
s3d.join(base, shoulder)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, BLOCK_WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT), z=BLOCK_HEIGHT - 0.1)
ribs = s3d.at(ribs, on=s3d.grid(6, 1, RIB_SPACING))
s3d.join(base, ribs)
s3d.hole(base, MOUNT_HOLE_DIA, depth=BLOCK_WIDTH + 2 * CHAMFER_DISTANCE, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).turn(rx=90))