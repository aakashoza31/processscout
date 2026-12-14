import sand3d as s3d
import math
OUTER_RADIUS = 45
INNER_RADIUS = 30
THICKNESS = 10
RIB_HEIGHT = 3
HOLE_DIAMETER = 5
HOLE_DEPTH = THICKNESS - 2
HOLE_COUNT = 6
EDGE_CHAMFER = 0.8
BOSS_RADIUS = INNER_RADIUS * 0.4
POCKET_WIDTH = OUTER_RADIUS * 0.6
POCKET_LENGTH = RIB_HEIGHT * 4
POCKET_DEPTH = THICKNESS * 0.3
SLOT_WIDTH = RIB_HEIGHT * 2
EXTERNAL_BOSS_RADIUS = RIB_HEIGHT * 1.5
EXTERNAL_BOSS_HEIGHT = THICKNESS * 0.5
OUTER_TOTAL_RADIUS = OUTER_RADIUS + RIB_HEIGHT
HOLE_CIRCLE_RADIUS = OUTER_RADIUS + RIB_HEIGHT / 2
SLOT_CENTER_X = OUTER_RADIUS + RIB_HEIGHT / 2
SLOT_DEPTH = RIB_HEIGHT * 2
result = s3d.cylinder("disk", OUTER_TOTAL_RADIUS * 2, THICKNESS)
s3d.chamfer(result, EDGE_CHAMFER, angle=20)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, THICKNESS)
s3d.join(result, boss)
s3d.hole(result, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS).move(z=THICKNESS))
s3d.pocket(result, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=result.face("top"))
slot = s3d.extrude("slot", s3d.rect(SLOT_DEPTH, SLOT_WIDTH), THICKNESS)
slot = s3d.at(slot, x=SLOT_CENTER_X + SLOT_DEPTH / 2)
s3d.cut(result, slot)
external_boss = s3d.cylinder("external boss", EXTERNAL_BOSS_RADIUS * 2, EXTERNAL_BOSS_HEIGHT)
external_boss = s3d.at(external_boss, x=SLOT_CENTER_X)
s3d.join(result, external_boss)