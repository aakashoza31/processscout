import sand3d as s3d
import math

SHAFT_DIAMETER = 30.0
COLLAR_OUTER_DIAMETER = 70.0
COLLAR_WIDTH = 15.0
BOSS_DIAMETER = 45.0
BOSS_HEIGHT = 10.0
KNURL_DEPTH = 2.0
KNURL_WIDTH = 3.0
KNURL_PITCH = 8.0
CHAMFER_DISTANCE = 2.0

collar = s3d.extrude("collar", s3d.circle(COLLAR_OUTER_DIAMETER), COLLAR_WIDTH)
s3d.hole(collar, SHAFT_DIAMETER)
boss_straight = s3d.at(s3d.cylinder("boss straight", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_DISTANCE), z=COLLAR_WIDTH)
boss_taper = s3d.at(s3d.cone("boss chamfer", BOSS_DIAMETER, CHAMFER_DISTANCE, d2=BOSS_DIAMETER - 2 * CHAMFER_DISTANCE), z=COLLAR_WIDTH + BOSS_HEIGHT - CHAMFER_DISTANCE)
s3d.join(collar, boss_straight, boss_taper)
cutter = s3d.at(s3d.box("knurl cutter", KNURL_WIDTH, KNURL_DEPTH, COLLAR_WIDTH), x=COLLAR_OUTER_DIAMETER / 2 - KNURL_DEPTH / 2)
s3d.cut(collar, cutter)