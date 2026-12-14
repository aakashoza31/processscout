import sand3d as s3d
import math

OUTER_RADIUS = 45
THICKNESS = 10
SLOT_WIDTH = 12
SLOT_HEIGHT = 8
CENTRAL_BOSS_RADIUS = 15
CENTRAL_BOSS_HEIGHT = 5
HOLE_DIAMETER = 6
HOLE_CIRCLE_RADIUS = 30
CHAMFER_SIZE = 2
HOLE_COUNT = 6
HOLE_ARC_DEGREES = 60

base = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
slot = s3d.transform(s3d.extrude("slot tool", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), THICKNESS * 3, both=True), z=THICKNESS / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=1)
boss = s3d.cylinder("boss", CENTRAL_BOSS_RADIUS * 2, CENTRAL_BOSS_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS, angle=HOLE_ARC_DEGREES))