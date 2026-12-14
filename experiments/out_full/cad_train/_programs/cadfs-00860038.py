import sand3d as s3d

BASE_RADIUS = 7.5
BASE_THICKNESS = 2.5
BOSS_RADIUS = 3.25
BOSS_HEIGHT = 7.4
SLOT_WIDTH = 1.5
SLOT_LENGTH = 16
SLOT_DEPTH = 1.5
HOLE_DIAMETER = 3.3

base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=base.face("bottom"))
s3d.hole(base, HOLE_DIAMETER)
