import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 30.0
BASE_THICKNESS = 6.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
HOLE_DIA = 5.0
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 1.0

base = s3d.box("Part", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, WALL_THICKNESS + BASE_THICKNESS), y=-BASE_HEIGHT / 2, z=(BASE_THICKNESS - WALL_THICKNESS) / 2)
s3d.cut(base, slot)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIA)