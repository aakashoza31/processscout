import sand3d as s3d
import math
OUTER_DIA = 80.0
FLANGE_THK = 8.0
BOSS_DIA = 30.0
BOSS_DEPTH = 4.0
CSK_HOLE_DIA = 4.0
CSK_HEAD_DIA = 6.8
CSK_ANGLE = 90.0
HOLE_SPACING = 40.0
RIB_WIDTH = 6.0
RIB_LEN = 30.0
RIB_HEIGHT = 3.0
CHAMFER_LEN = 1.0
CSK_DEPTH = (CSK_HEAD_DIA / 2 - CSK_HOLE_DIA / 2) / math.tan(math.radians(CSK_ANGLE / 2))
flange = s3d.cylinder("Flange", OUTER_DIA, FLANGE_THK)
cavity = s3d.at(s3d.cylinder("Boss recess", BOSS_DIA, BOSS_DEPTH + 1.0), z=FLANGE_THK - BOSS_DEPTH - 2.0)
s3d.cut(flange, cavity)
s3d.hole(flange, CSK_HOLE_DIA, on=s3d.grid(2, 1, HOLE_SPACING), csk=(CSK_HEAD_DIA, CSK_ANGLE))
rib = s3d.box("Rib", RIB_LEN, RIB_WIDTH, RIB_HEIGHT)
s3d.join(flange, rib)