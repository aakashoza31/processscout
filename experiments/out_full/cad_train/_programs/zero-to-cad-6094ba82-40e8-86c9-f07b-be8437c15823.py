import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CHAMFER_SIZE = 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
BOSS_ROWS = 3
BOSS_COLUMNS = 4
BOSS_SPACING_X = 20.0
BOSS_SPACING_Y = 20.0
MOUNT_HOLE_DIA = 6.0
COUNTERBORE_DIA = 10.0
COUNTERBORE_DEPTH = 2.0
MOUNT_SPACING_X = 70.0
MOUNT_SPACING_Y = 60.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 3.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
RIB_COUNT = int(PLATE_LENGTH / RIB_SPACING)

part = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.grid(BOSS_COLUMNS, BOSS_ROWS, BOSS_SPACING_X, BOSS_SPACING_Y), z=PLATE_THICKNESS)
s3d.join(part, bosses)
# The specified counterbores sit above the plate and do not intersect it; the bores pass through.
s3d.hole(part, MOUNT_HOLE_DIA, depth=PLATE_THICKNESS + BOSS_HEIGHT + RIB_THICKNESS, on=s3d.grid(2, 2, MOUNT_SPACING_X, MOUNT_SPACING_Y))
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_LENGTH, POCKET_WIDTH, POCKET_DEPTH), z=PLATE_THICKNESS + BOSS_HEIGHT - POCKET_DEPTH)
s3d.cut(part, pocket)
rib = s3d.box("Underside rib", RIB_WIDTH, PLATE_WIDTH, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=-RIB_THICKNESS)
s3d.join(part, ribs)
s3d.chamfer(part, CHAMFER_SIZE, edges="side", angle=89.0)