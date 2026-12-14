import sand3d as s3d
import math

OUTER_RADIUS = 30.0
WALL_THICKNESS = 5.0
HEIGHT_BODY = 15.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
INSERT_OFFSET_RADIUS = 20.0
INSERT_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 3.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_CENTER_OFFSET = 10.0

body = s3d.cylinder("body", 2 * (OUTER_RADIUS + WALL_THICKNESS), HEIGHT_BODY + 2 * WALL_THICKNESS)
inner = s3d.cylinder("cavity", 2 * OUTER_RADIUS, HEIGHT_BODY)
body = s3d.cut(body, s3d.at(inner, z=WALL_THICKNESS))
slot = s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, HEIGHT_BODY / 2 + WALL_THICKNESS)
slot = s3d.at(slot, x=SLOT_CENTER_OFFSET, z=HEIGHT_BODY + WALL_THICKNESS - (HEIGHT_BODY / 2 + WALL_THICKNESS) / 2)
body = s3d.cut(body, slot)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, z=HEIGHT_BODY + 2 * WALL_THICKNESS)
body = s3d.join(body, boss)
s3d.hole(body, INSERT_DIAMETER, on=s3d.ring(2, INSERT_OFFSET_RADIUS), cbore=(CBORE_DIAMETER, CBORE_DEPTH))
s3d.chamfer(body, CHAMFER_SIZE, angle=30)