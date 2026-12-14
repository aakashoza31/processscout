import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 30.0
BLOCK_DRAFT_ANGLE = 2.0
BOSS_LENGTH = 40.0
BOSS_WIDTH = 30.0
BOSS_HEIGHT = 20.0
COUNTERSINK_DIA = 12.0
SCREW_DIA = 8.0
COUNTERSINK_ANGLE = 45.0
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 10.0
HOLE_OFFSET_X = BLOCK_LENGTH / 2 - 10.0
HOLE_OFFSET_Y = BLOCK_WIDTH / 2 - 10.0

base = s3d.extrude("base", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH), BLOCK_HEIGHT, taper=-BLOCK_DRAFT_ANGLE)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all", angle=30)
rib_x = s3d.at(s3d.box("long rib", BLOCK_LENGTH - 20.0, RIB_THICKNESS, RIB_HEIGHT), z=BLOCK_HEIGHT)
rib_y = s3d.at(s3d.box("cross rib", RIB_THICKNESS, BLOCK_WIDTH - 20.0, RIB_HEIGHT), z=BLOCK_HEIGHT)
boss = s3d.at(s3d.box("boss", BOSS_LENGTH, BOSS_WIDTH, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, rib_x, rib_y, boss)
s3d.hole(base, SCREW_DIA, on=(0, 0), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
s3d.hole(base, SCREW_DIA, on=s3d.Frame((0, -HOLE_OFFSET_Y, BLOCK_HEIGHT / 2), normal=(1, 0, 0)))
s3d.hole(base, SCREW_DIA, on=s3d.Frame((-HOLE_OFFSET_X, 0, BLOCK_HEIGHT / 2), normal=(0, 1, 0)))
