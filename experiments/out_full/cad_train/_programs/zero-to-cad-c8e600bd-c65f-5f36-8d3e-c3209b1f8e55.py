import sand3d as s3d
import math
OUTER_RADIUS = 30
CLAMP_LENGTH = 70
CLAMP_THICKNESS = 5
BOSS_RADIUS = 8
BOSS_HEIGHT = 20
COUNTERBORE_RADIUS = 2
COUNTERBORE_DIA = 8
COUNTERBORE_DEPTH = 8
FILLET_RADIUS = 2
INNER_SLOT_WIDTH = 12
SLOT_LENGTH = 45
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 30
CHAMFER_SIZE = 1
body = s3d.tube("clamp", OUTER_RADIUS * 2, (OUTER_RADIUS - CLAMP_THICKNESS) * 2, CLAMP_LENGTH)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT * 2)
boss = s3d.at(boss, x=OUTER_RADIUS - CLAMP_THICKNESS / 2, z=CLAMP_LENGTH / 2 - BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(body, boss)
s3d.hole(body, COUNTERBORE_RADIUS * 2, depth=BOSS_HEIGHT * 2, on=(OUTER_RADIUS - CLAMP_THICKNESS / 2, 0))
cbore = s3d.cylinder("counterbore", COUNTERBORE_DIA, COUNTERBORE_DEPTH)
cbore = s3d.at(cbore, x=OUTER_RADIUS - CLAMP_THICKNESS / 2, z=CLAMP_LENGTH / 2 + 2)
s3d.cut(body, cbore)
slot = s3d.box("slot", CLAMP_THICKNESS * 2, INNER_SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=OUTER_RADIUS, z=(CLAMP_LENGTH - SLOT_LENGTH) / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=15)