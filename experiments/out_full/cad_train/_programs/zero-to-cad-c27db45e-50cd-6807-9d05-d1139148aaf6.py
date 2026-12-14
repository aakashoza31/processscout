import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
BASE_THICKNESS = 8.0
BOSS_WIDTH = 30.0
BOSS_DEPTH = 20.0
BOSS_HEIGHT = 4.0
TAP_DIAMETER = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0

base = s3d.extrude("base", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), BASE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_DEPTH, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)
slot_y = DEPTH / 2 - SLOT_OFFSET
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, BASE_THICKNESS + 2 * CHAMFER_DISTANCE), y=slot_y, z=0)
s3d.cut(base, slot)
s3d.hole(base, TAP_DIAMETER, on=(0, 0))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")