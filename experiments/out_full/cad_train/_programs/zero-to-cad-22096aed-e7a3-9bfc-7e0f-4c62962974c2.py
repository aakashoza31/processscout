import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 10.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = 5.0
TAB_POCKET_MARGIN = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
BOSS_RECESS_DEPTH = 4.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 40.0

base = s3d.box("MotorMount", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, PLATE_LENGTH / 2))
s3d.join(base, ribs)
tab_x = PLATE_LENGTH / 2 - TAB_THICKNESS / 2
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT), x=tab_x)
s3d.join(base, tab)
pocket_width = TAB_THICKNESS - 2 * TAB_POCKET_MARGIN
pocket_length = TAB_WIDTH - 2 * TAB_POCKET_MARGIN
pocket_depth = TAB_HEIGHT - 2
pocket = s3d.at(s3d.box("tab_pocket", pocket_width, pocket_length, pocket_depth), x=tab_x)
s3d.cut(base, pocket)
boss_x = -PLATE_LENGTH / 2 + BOSS_DIAMETER / 2
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=boss_x)
s3d.join(base, boss)
s3d.hole(base, BOSS_DIAMETER - 4, on=s3d.Frame((boss_x, 0, 0), normal=(0, 0, -1)), depth=BOSS_RECESS_DEPTH)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, PLATE_WIDTH / 2 - HOLE_SPACING / 2))