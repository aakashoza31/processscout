import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
CHAMFER = 2.0
RIB_THICKNESS = 5.0
RIB_WIDTH = 20.0
RIB_HEIGHT = 6.0

base = s3d.box("Base", LENGTH, WIDTH, THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER), z=THICKNESS)
chamfered_top = s3d.at(s3d.cone("Boss chamfer", BOSS_DIAMETER, CHAMFER, d2=BOSS_DIAMETER - 2 * CHAMFER), z=THICKNESS + BOSS_HEIGHT - CHAMFER)
ribs = s3d.at(s3d.box("Side rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 1, LENGTH + RIB_THICKNESS).move(z=0))
s3d.join(base, boss, chamfered_top, ribs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))