import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 12.0
CORNER_BOSS_SIZE = 20.0
CORNER_BOSS_HEIGHT = 12.0
CENTRAL_HOLE_DIAMETER = 22.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
SIDE_SLOT_LENGTH = 30.0
SIDE_SLOT_WIDTH = 6.0
SIDE_SLOT_DEPTH = 4.0

base = s3d.extrude("BasePlate", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, r=FILLET_RADIUS), BLOCK_THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
slot = s3d.at(s3d.extrude("SideSlotCutter", s3d.rect(SIDE_SLOT_LENGTH, SIDE_SLOT_WIDTH), SIDE_SLOT_DEPTH + FILLET_RADIUS), y=BLOCK_WIDTH / 2 - SIDE_SLOT_WIDTH / 2, z=BLOCK_THICKNESS - SIDE_SLOT_DEPTH)
slot_other = s3d.transform(s3d.copy(slot), mirror="y")
base = s3d.cut(base, slot, slot_other)

boss = s3d.extrude("CornerBoss", s3d.rect(CORNER_BOSS_SIZE, CORNER_BOSS_SIZE), CORNER_BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_SIZE, edges="top")
boss_dx = (BLOCK_LENGTH - CORNER_BOSS_SIZE) / 2
boss_dy = (BLOCK_WIDTH - CORNER_BOSS_SIZE) / 2
bosses = [s3d.at(s3d.copy(boss), x=x, y=y, z=BLOCK_THICKNESS / 2) for x, y in [(boss_dx, boss_dy), (-boss_dx, boss_dy), (boss_dx, -boss_dy), (-boss_dx, -boss_dy)]]
s3d.delete(boss)
base = s3d.join(base, bosses)