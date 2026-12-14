import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 8.0
CORNER_RADIUS = 5.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 20.0
BOSS_TOP_CHAMFER = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_X = BASE_WIDTH / 2 - 15.0
HOLE_OFFSET_Y = BASE_LENGTH / 2 - 15.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, r=CORNER_RADIUS), BASE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT)
boss = s3d.chamfer(boss, BOSS_TOP_CHAMFER, edges="top")
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
ribs = s3d.at(s3d.box("underside ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 3, RIB_SPACING, RIB_SPACING))
s3d.join(base, ribs)