import sand3d as s3d

OUTER_RADIUS = 45
BASE_THICKNESS = 8
BOSS_RADIUS = 12
BOSS_HEIGHT = 10
FILLET_RADIUS = 0.5
CHAMFER_DISTANCE = 1
SLOT_WIDTH = 6
SLOT_DEPTH = 30
HOLE_DIAMETER = 5
HOLE_PITCH_RADIUS = 30
HOLE_COUNT = 6
SLOT_COUNT = 3

base = s3d.cylinder("base", OUTER_RADIUS * 2, BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT - BASE_THICKNESS), z=BASE_THICKNESS)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="all")
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PITCH_RADIUS))
slot = s3d.at(s3d.box("slot cutter", SLOT_DEPTH, SLOT_WIDTH, BASE_THICKNESS), on=s3d.ring(SLOT_COUNT, OUTER_RADIUS - SLOT_DEPTH / 2))
s3d.cut(base, slot)