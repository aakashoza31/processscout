import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
BASE_THICKNESS = 8.0
BOSS_DIAMETER = 25.0
BOSS_HEIGHT = 15.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
CSK_HOLE_DIAMETER = 5.0
CSK_DIAMETER = 10.0
CSK_ANGLE = 82.0
HOLE_CIRCLE_RADIUS = 30.0
HOLE_COUNT = 12

base = s3d.extrude("Base", s3d.polygon(6, HEX_FLAT_TO_FLAT / (3 ** 0.5)), BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, boss)