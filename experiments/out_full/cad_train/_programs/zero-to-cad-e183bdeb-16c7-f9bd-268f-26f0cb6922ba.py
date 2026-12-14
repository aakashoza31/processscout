import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
BLOCK_HEIGHT = 30.0
BOSS_EXTRA = 5.0
BOSS_RADIUS = INNER_RADIUS + BOSS_EXTRA
BOSS_HEIGHT = 8.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 8.0
SLOT_HEIGHT = 20.0
SLOT_COUNT = 6
CHAMFER_DIST = 1.0

base = s3d.cylinder("base", OUTER_RADIUS * 2, BLOCK_HEIGHT)
s3d.hole(base, INNER_RADIUS * 2, depth=BLOCK_HEIGHT)
s3d.join(base, s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BLOCK_HEIGHT))
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, SLOT_DEPTH), x=OUTER_RADIUS - SLOT_DEPTH / 2, z=SLOT_DEPTH / 2)
frames = s3d.ring(SLOT_COUNT, 0, on=s3d.Frame(normal=(0, 1, 0)))
s3d.cut(base, s3d.at(slot, on=frames))
s3d.chamfer(base, CHAMFER_DIST, angle=30)
