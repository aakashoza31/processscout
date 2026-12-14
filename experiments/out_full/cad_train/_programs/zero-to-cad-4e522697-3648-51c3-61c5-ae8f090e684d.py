import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
SPACER_HEIGHT = 30.0
WALL_THICKNESS = 6.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 8.0
RIB_COUNT = 6
RIB_WIDTH = 5.0
RIB_HEIGHT = 12.0
RIB_DEPTH = 3.0
CHAMFER = 1.5

base = s3d.cylinder("Spacer", OUTER_DIAMETER, SPACER_HEIGHT)
s3d.chamfer(base, CHAMFER, edges="top")
s3d.hole(base, BOSS_DIAMETER, depth=BOSS_DEPTH, on=s3d.Frame((0, 0, SPACER_HEIGHT)))
rib = s3d.cylinder("rib", RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 + RIB_DEPTH / 2))
ribs = s3d.at(ribs, z=(SPACER_HEIGHT - RIB_HEIGHT) / 2)
s3d.join(base, ribs)