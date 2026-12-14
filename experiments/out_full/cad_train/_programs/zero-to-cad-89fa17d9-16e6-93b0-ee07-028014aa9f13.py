import sand3d as s3d
import math

OUTER_RADIUS = 20.0
INNER_RADIUS = 15.0
TUBE_LENGTH = 60.0
FLANGE_OUTER_RADIUS = 30.0
FLANGE_THICKNESS = 8.0
CHAMFER_SIZE = 2.0
BOSS_WIDTH = 12.0
BOSS_DEPTH = 8.0
BOSS_HEIGHT = 10.0
BOSS_OFFSET_ANGLE = 45.0

CHAMFER_OUTER_RADIUS = INNER_RADIUS + CHAMFER_SIZE
BORE_HEIGHT = TUBE_LENGTH - CHAMFER_SIZE
CUTTER_EXTRA_DEPTH = 1.0
RADIAL_CLEARANCE = 1.0
BOSS_CENTER_RADIUS = OUTER_RADIUS + BOSS_DEPTH / 2
BOSS_CENTER_Z = TUBE_LENGTH / 2 + BOSS_HEIGHT / 2

body = s3d.cylinder("tube", 2 * OUTER_RADIUS, TUBE_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_OUTER_RADIUS, FLANGE_THICKNESS), z=TUBE_LENGTH)
s3d.join(body, flange)
bore = s3d.at(s3d.cylinder("bore", 2 * INNER_RADIUS, BORE_HEIGHT + CUTTER_EXTRA_DEPTH), z=CHAMFER_SIZE)
s3d.cut(body, bore)
chamfer_cutter = s3d.at(s3d.cone("bottom opening chamfer cutter", 2 * CHAMFER_OUTER_RADIUS, CHAMFER_SIZE + CUTTER_EXTRA_DEPTH, d2=2 * INNER_RADIUS), z=0)
s3d.cut(body, chamfer_cutter)
boss = s3d.extrude("mounting boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH), BOSS_HEIGHT)
bosses = s3d.at(boss, on=s3d.ring(4, BOSS_CENTER_RADIUS, start=BOSS_OFFSET_ANGLE), z=BOSS_CENTER_Z)
s3d.join(body, bosses)