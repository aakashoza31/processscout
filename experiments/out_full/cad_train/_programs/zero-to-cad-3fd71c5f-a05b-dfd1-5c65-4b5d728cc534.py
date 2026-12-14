import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 20.0
BASE_CHAMFER = 2.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 10.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 30.0
SLOT_OFFSET = 30.0
HOLE_DIAMETER = 4.0
HOLE_X_SPACING = 30.0
HOLE_Y_SPACING = 30.0
HOLE_X_COUNT = 2
HOLE_Y_COUNT = 2
EDGE_CHAMFER = 1.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=BASE_CHAMFER), HEIGHT)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_X_COUNT, HOLE_Y_COUNT, HOLE_X_SPACING, HOLE_Y_SPACING))
slot = s3d.box("SideSlot", SLOT_WIDTH, SLOT_DEPTH, HEIGHT + BOSS_HEIGHT + 2 * max(WIDTH, DEPTH, HEIGHT, BOSS_HEIGHT))
slot = s3d.at(slot, x=SLOT_OFFSET, z=HEIGHT/2 - max(WIDTH, DEPTH, HEIGHT, BOSS_HEIGHT))
s3d.cut(base, slot, s3d.transform(s3d.copy(slot), mirror="x"))
s3d.chamfer(base, EDGE_CHAMFER, angle=80)
