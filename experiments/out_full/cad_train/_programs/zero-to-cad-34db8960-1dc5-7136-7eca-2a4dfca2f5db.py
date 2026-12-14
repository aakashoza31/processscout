import sand3d as s3d
import math
ARM_LENGTH = 40.0
BAR_WIDTH = 20.0
CENTER_VOID_WIDTH = 8.0
CENTER_VOID_LENGTH = 8.0
THICKNESS = 10.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
POCKET_DEPTH = 4.0
BOSS_MARGIN = 1.0
CROSS_SPAN = 2 * ARM_LENGTH + CENTER_VOID_LENGTH
BOSS_RADIUS = CENTER_VOID_WIDTH / 2 + BOSS_MARGIN
BOSS_HEIGHT = THICKNESS * 0.5
POCKET_WIDTH = BAR_WIDTH * 0.6
POCKET_CENTER_OFFSET = ARM_LENGTH / 2 + CENTER_VOID_LENGTH / 2
HOLE_CENTER_OFFSET = ARM_LENGTH + CENTER_VOID_LENGTH / 2
base = s3d.extrude("Cross base", s3d.rect(BAR_WIDTH, CROSS_SPAN), THICKNESS)
horizontal = s3d.extrude("Horizontal arm", s3d.rect(CROSS_SPAN, BAR_WIDTH), THICKNESS)
s3d.join(base, horizontal)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.hole(base, CENTER_VOID_WIDTH, on=(0, 0), depth=THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(4, HOLE_CENTER_OFFSET, start=0, angle=360), depth=THICKNESS)
pocket_tool = s3d.extrude("Pocket tool", s3d.rect(POCKET_WIDTH, ARM_LENGTH), POCKET_DEPTH)
for x, y in [(0, POCKET_CENTER_OFFSET), (0, -POCKET_CENTER_OFFSET), (POCKET_CENTER_OFFSET, 0), (-POCKET_CENTER_OFFSET, 0)]:
    s3d.cut(base, s3d.at(s3d.copy(pocket_tool), x=x, y=y, z=THICKNESS / 2))
s3d.delete(pocket_tool)
boss = s3d.at(s3d.cylinder("Central mounting boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=THICKNESS - BOSS_HEIGHT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_SIZE, angle=60)
