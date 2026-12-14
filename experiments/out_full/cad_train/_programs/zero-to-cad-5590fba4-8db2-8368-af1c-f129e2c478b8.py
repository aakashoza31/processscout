import sand3d as s3d
import math

OUTER_DIA = 50.0
HEIGHT = 30.0
SHELL_THK = 3.0
CSK_DIA = 8.0
CSK_HEAD_DIA = 14.0
CSK_ANGLE = 90.0
CHAMFER = 1.0
RIB_THK = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0

body = s3d.cylinder("Part", OUTER_DIA, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIA - 2 * SHELL_THK, HEIGHT - 2 * SHELL_THK), z=SHELL_THK)
s3d.cut(body, cavity)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, chamfer=CHAMFER), RIB_THK), z=HEIGHT)
ribs = s3d.at(ribs, on=s3d.grid(3, 2, RIB_SPACING, RIB_SPACING))
s3d.join(body, ribs)
s3d.hole(body, CSK_DIA, on=s3d.grid(3, 2, RIB_SPACING, RIB_SPACING).move(z=HEIGHT + RIB_THK), csk=(CSK_HEAD_DIA, CSK_ANGLE))
bottom = s3d.Frame((0, 0, 0), normal=(0, 0, -1))
s3d.hole(body, CSK_DIA, on=bottom, csk=(CSK_HEAD_DIA, CSK_ANGLE))