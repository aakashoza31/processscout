import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 12.0
WALL_THICKNESS = 4.0
HOLE_WIDTH = 8.0
HOLE_HEIGHT = 4.0
HOLE_SPACING = 30.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
CHAMFER_SIZE = 1.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = BLOCK_HEIGHT / 2
POCKET_WIDTH = BLOCK_WIDTH * 0.6
POCKET_DEPTH = BLOCK_HEIGHT * 0.4
SLOT_DEPTH = BLOCK_HEIGHT + 0.5

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.chamfer(part, CHAMFER_SIZE)
s3d.pocket(part, s3d.rect(BLOCK_LENGTH * 0.6, POCKET_WIDTH), depth=POCKET_DEPTH, on=part.face("bottom"))
s3d.pocket(part, s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), depth=SLOT_DEPTH, on=s3d.grid(3, 1, HOLE_SPACING, on=part.face("bottom")))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(part, boss)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, BLOCK_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(2, 1, BLOCK_LENGTH / 2))
s3d.join(part, ribs)