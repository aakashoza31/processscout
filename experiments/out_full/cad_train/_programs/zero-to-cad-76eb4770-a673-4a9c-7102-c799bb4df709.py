import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_THICKNESS = 10.0
BOSS_DIAMETER = 25.0
BOSS_HEIGHT = 8.0
SLOT_LENGTH = 70.0
SLOT_WIDTH = 12.0
SLOT_OFFSET = 20.0
COUNTERBORE_RADIUS = 3.0
COUNTERBORE_OUTER = 6.0
COUNTERBORE_DEPTH = 2.5
EDGE_FILLET_RADIUS = 3.0
TOP_FILLET_RADIUS = 2.0

plate = s3d.extrude("plate", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="side")
top = plate.face("top")
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=BLOCK_THICKNESS / 2, on=[top.move(y=SLOT_OFFSET), top.move(y=-SLOT_OFFSET)])
s3d.hole(plate, COUNTERBORE_RADIUS, on=[top.move(x=x, y=y) for x in (-SLOT_LENGTH / 2, SLOT_LENGTH / 2) for sy in (SLOT_OFFSET, -SLOT_OFFSET) for y in (sy - SLOT_WIDTH / 2, sy + SLOT_WIDTH / 2)])
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_THICKNESS)
s3d.fillet(boss, TOP_FILLET_RADIUS, edges="top")
s3d.join(plate, boss)