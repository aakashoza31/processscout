import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_HEIGHT = 12.0
INNER_CUT_DIA = 30.0
BOSS_DIAMETER = 40.0
BOSS_HEIGHT = 15.0
HOLE_DIAMETER = 6.0
COUNTERSINK_ANGLE = 90.0
COUNTERSINK_DIA = 12.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 4.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = BASE_HEIGHT

part = s3d.box("part", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
s3d.hole(part, INNER_CUT_DIA)
s3d.pocket(part, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH)

rib_y = s3d.at(s3d.box("side rib", BASE_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=BASE_WIDTH / 2 + RIB_THICKNESS / 2)
rib_y_other = s3d.at(s3d.copy(rib_y), y=-(BASE_WIDTH / 2 + RIB_THICKNESS / 2))
rib_x = s3d.at(s3d.box("end rib", RIB_THICKNESS, BASE_WIDTH, RIB_HEIGHT), x=BASE_LENGTH / 2 + RIB_THICKNESS / 2)
rib_x_other = s3d.at(s3d.copy(rib_x), x=-(BASE_LENGTH / 2 + RIB_THICKNESS / 2))
s3d.join(part, rib_y, rib_y_other, rib_x, rib_x_other)

boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(part, boss)
s3d.hole(part, HOLE_DIAMETER, depth=COUNTERSINK_DIA, on=s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(z=BASE_HEIGHT + BOSS_HEIGHT))