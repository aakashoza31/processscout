import sand3d as s3d
import math

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 8.0
BOSS_RADIUS = 30.0
BOSS_HEIGHT = 12.0
CHAMFER_ANGLE = 30.0
CHAMFER_DISTANCE = 2.0
HOLE_DIA = 6.0
COUNTERSINK_DIA = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_PATTERN_RADIUS = BOSS_RADIUS - 5.0

chamfer_height = CHAMFER_DISTANCE * math.tan(math.radians(CHAMFER_ANGLE))
straight_height = BOSS_HEIGHT - chamfer_height
hole_depth = (COUNTERSINK_DIA / 2 - HOLE_DIA / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
plate = s3d.box("flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, straight_height), z=FLANGE_THICKNESS)
top = s3d.at(s3d.cone("boss_chamfer", BOSS_RADIUS * 2, chamfer_height, d2=(BOSS_RADIUS - CHAMFER_DISTANCE) * 2), z=FLANGE_THICKNESS + straight_height)
s3d.join(plate, boss, top)
s3d.hole(plate, HOLE_DIA, on=s3d.ring(6, HOLE_PATTERN_RADIUS), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))