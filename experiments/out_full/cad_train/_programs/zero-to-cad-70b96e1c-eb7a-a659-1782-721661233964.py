import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 12.0
CHAMFER_SIZE = 0.8
HEX_FLAT = 12.0
HEX_DEPTH = 8.0
BOLT_HOLE_DIA = 4.0
BOLT_HOLE_RADIUS = OUTER_DIAMETER / 2 - 10.0
BOLT_HOLE_COUNT = 4
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_COUNT = 3
BOSS_RING_THICKNESS = 2.0
BOSS_HEIGHT = THICKNESS / 4

base = s3d.extrude("Base", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, BOLT_HOLE_DIA, on=s3d.ring(BOLT_HOLE_COUNT, BOLT_HOLE_RADIUS))
outer_slots = s3d.at(s3d.extrude("Outer slot cutters", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + CHAMFER_SIZE * 4), z=-CHAMFER_SIZE * 2, on=s3d.ring(SLOT_COUNT, OUTER_DIAMETER / 2 - SLOT_WIDTH / 2))
s3d.cut(base, outer_slots)
boss = s3d.at(s3d.tube("Boss", INNER_DIAMETER + 2 * BOSS_RING_THICKNESS, INNER_DIAMETER - 2 * BOSS_RING_THICKNESS, BOSS_HEIGHT), on=base.face("top"))
s3d.join(base, boss)
through_slots = s3d.at(s3d.extrude("Through slot cutters", s3d.rect(SLOT_WIDTH, THICKNESS * 2), THICKNESS + CHAMFER_SIZE * 4), z=-CHAMFER_SIZE * 2, on=s3d.ring(SLOT_COUNT, (INNER_DIAMETER + OUTER_DIAMETER) / 4))
s3d.cut(base, through_slots)