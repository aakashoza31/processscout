import sand3d as s3d
import math

CHUTE_LEN = 80.0
CHUTE_W = 40.0
CHUTE_H = 30.0
WALL_T = 2.0
RIB_H = 3.0
RIB_W = 12.0
RIB_T = 1.5
SLOPE_ANG = 12.0
CSK_D = 6.0
CSK_DEPTH = 8.0
CSK_ANG = 82.0

slope_rise = math.tan(math.radians(SLOPE_ANG)) * CHUTE_LEN
body = s3d.box("Chute", CHUTE_LEN, CHUTE_W, CHUTE_H)
cavity = s3d.at(s3d.box("Cavity", CHUTE_LEN - 2 * WALL_T, CHUTE_W - 2 * WALL_T, CHUTE_H - 2 * WALL_T), z=WALL_T)
s3d.cut(body, cavity)
wedge = s3d.extrude("Slope cut", s3d.poly([(-CHUTE_W / 2, WALL_T), (CHUTE_LEN / 2, WALL_T), (CHUTE_LEN / 2, WALL_T - slope_rise)]), CHUTE_W, on=s3d.Frame((0, CHUTE_W / 2, 0), normal=(0, -1, 0), up=(1, 0, 0)))
s3d.cut(body, wedge)
rib = s3d.at(s3d.box("Rib", CHUTE_LEN, RIB_W, RIB_T), z=WALL_T)
clip = s3d.at(s3d.box("Rib clip", CHUTE_LEN - 2 * WALL_T, CHUTE_W - 2 * WALL_T, CHUTE_H - 2 * WALL_T), z=WALL_T)
s3d.intersect(rib, clip)
s3d.join(body, rib)
s3d.hole(body, CSK_D, on=s3d.Frame((CHUTE_LEN / 2, 0, CHUTE_H / 2), normal=(1, 0, 0), up=(0, 0, 1)), csk=(CSK_DEPTH, CSK_ANG))