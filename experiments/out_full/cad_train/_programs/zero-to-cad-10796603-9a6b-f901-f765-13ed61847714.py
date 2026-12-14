import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 10.0
KEYWAY_WIDTH = 5.0
KEYWAY_DEPTH = 3.0
KEYWAY_OFFSET = 15.0
KEYWAY_LENGTH = JAW_LENGTH - 2 * KEYWAY_OFFSET
MOUNT_BOSS_DIAM = 12.0
MOUNT_BOSS_DEPTH = 4.0
MOUNT_BOSS_OFFSET = 10.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIA = 4.0
HOLE_OFFSET_X = 20.0
HOLE_OFFSET_Y = 10.0
POCKET_DEPTH = 2.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
NUM_RIBS = int((JAW_LENGTH - 20) // RIB_SPACING)

jaw = s3d.box("jaw", JAW_LENGTH, JAW_HEIGHT, JAW_THICKNESS)
s3d.fillet(jaw, FILLET_RADIUS)
keyway = s3d.extrude("keyway", s3d.rect(KEYWAY_LENGTH, KEYWAY_WIDTH), KEYWAY_DEPTH)
keyway = s3d.at(keyway, x=-JAW_LENGTH / 2 + KEYWAY_OFFSET, z=JAW_THICKNESS - KEYWAY_DEPTH)
s3d.cut(jaw, keyway)
mount = s3d.cylinder("mount recess", MOUNT_BOSS_DIAM, MOUNT_BOSS_DEPTH)
mount = s3d.at(mount, x=-JAW_LENGTH / 2 + MOUNT_BOSS_OFFSET, z=JAW_THICKNESS - MOUNT_BOSS_DEPTH)
s3d.cut(jaw, mount)
s3d.hole(jaw, HOLE_DIA, depth=JAW_LENGTH + 2 * JAW_THICKNESS, on=[s3d.Frame((-JAW_LENGTH / 2 + HOLE_OFFSET_X, HOLE_OFFSET_Y, JAW_THICKNESS / 2), normal=(1, 0, 0)), s3d.Frame((-JAW_LENGTH / 2 + HOLE_OFFSET_X, -HOLE_OFFSET_Y, JAW_THICKNESS / 2), normal=(1, 0, 0))])
pocket = s3d.extrude("underside pocket", s3d.rect(JAW_LENGTH - 10, JAW_HEIGHT - 10), POCKET_DEPTH)
s3d.cut(jaw, pocket)
ribs = s3d.extrude("rib slots", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), JAW_THICKNESS + JAW_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(NUM_RIBS, 1, RIB_SPACING).move(x=-RIB_SPACING / 2))
s3d.cut(jaw, ribs)