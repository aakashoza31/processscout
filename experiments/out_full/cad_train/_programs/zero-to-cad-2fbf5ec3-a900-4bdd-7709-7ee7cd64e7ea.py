import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
CAVITY_WIDTH = 20.0
CAVITY_HEIGHT = 10.0
CAVITY_DEPTH = 60.0
FRONT_CHAMFER = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
FILLET_RADIUS = 1.0
KEY_SLOT_WIDTH = 4.0
KEY_SLOT_LENGTH = 30.0
KEY_SLOT_DEPTH = 5.0

part = s3d.box("Part", BLOCK_WIDTH, BLOCK_HEIGHT, BLOCK_LENGTH)
s3d.chamfer(part, FRONT_CHAMFER, edges="top")
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.pocket(part, s3d.rect(CAVITY_WIDTH, CAVITY_HEIGHT), depth=CAVITY_DEPTH, on=part.face("top").offset(-0.01))
s3d.hole(part, MOUNT_HOLE_DIA, on=[s3d.Frame((-BLOCK_WIDTH / 2, 0, BLOCK_LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)), s3d.Frame((-BLOCK_WIDTH / 2, 0, BLOCK_LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1))])
s3d.pocket(part, s3d.rect(KEY_SLOT_LENGTH, KEY_SLOT_WIDTH), depth=KEY_SLOT_DEPTH, on=part.face("top").move(y=BLOCK_HEIGHT / 4))