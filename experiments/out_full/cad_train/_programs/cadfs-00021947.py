import sand3d as s3d

BASE_RADIUS = 15.0
BASE_DEPTH = 6.0
BOSS_RADIUS = 3.5
BOSS_HEIGHT = 1.0
HOLE_RADIUS = 1.5
BOTTOM_PAD_RADIUS = 4.0
BOTTOM_PAD_DEPTH = 1.0
HOLE_SPACING = 6.0

base = s3d.cylinder("Base", BASE_RADIUS * 2, BASE_DEPTH)
boss = s3d.at(s3d.cylinder("TopBoss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_DEPTH)
s3d.join(base, boss)
pad = s3d.at(s3d.cylinder("BottomPad", BOTTOM_PAD_RADIUS * 2, BOTTOM_PAD_DEPTH), z=-BOTTOM_PAD_DEPTH)
s3d.join(base, pad)
s3d.hole(base, HOLE_RADIUS * 2, depth=BASE_DEPTH + BOSS_HEIGHT + BOTTOM_PAD_DEPTH + 2, on=[(0, 0), (0, HOLE_SPACING), (-HOLE_SPACING, 0), (0, -HOLE_SPACING), (HOLE_SPACING, 0)])