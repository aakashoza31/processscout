import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
BOSS_DIAMETER = 30.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 8.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 25.0
HOLE_SPACING_Y = 15.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_TAB_LENGTH = 20.0
MOUNT_TAB_WIDTH = 10.0
MOUNT_TAB_THICKNESS = 5.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 4.0

x_shift = -MOUNT_TAB_LENGTH / 2 + MOUNT_TAB_THICKNESS / 4
base = s3d.at(s3d.box("Base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), x=x_shift)
tab = s3d.at(s3d.box("Mount tab", MOUNT_TAB_LENGTH, MOUNT_TAB_THICKNESS, MOUNT_TAB_WIDTH), x=BLOCK_LENGTH / 2 + MOUNT_TAB_LENGTH / 2 - MOUNT_TAB_THICKNESS / 2 + x_shift, z=BLOCK_HEIGHT / 2)
s3d.join(base, tab)
rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, BLOCK_WIDTH - 10), RIB_HEIGHT)
s3d.fillet(rib, FILLET_RADIUS, edges="top")
ribs = s3d.at(rib, on=s3d.grid(5, 1, RIB_SPACING).move(x=-10 + x_shift), z=BLOCK_HEIGHT)
s3d.join(base, ribs)
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), x=x_shift, z=BLOCK_HEIGHT + RIB_HEIGHT - POCKET_DEPTH)
s3d.cut(base, pocket)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=x_shift))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")