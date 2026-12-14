import sand3d as s3d
import math

OUTER_FLAT = 80
THICKNESS = 10
CENTRAL_HOLE_DIA = 15
BOSS_OUTER_DIA = 30
BOSS_HEIGHT = 5
CHAMFER_SIZE = 1
SCREW_HOLE_DIA = 6.5
SCREW_PATTERN_RADIUS = 30
POCKET_WIDTH = 20
POCKET_LENGTH = 30
POCKET_DEPTH = 4

plate = s3d.extrude("Hexagonal plate", s3d.polygon(6, OUTER_FLAT / math.cos(math.radians(30))), THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")
boss = s3d.at(s3d.cylinder("Boss", BOSS_OUTER_DIA, BOSS_HEIGHT), z=THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, SCREW_HOLE_DIA, on=s3d.ring(6, SCREW_PATTERN_RADIUS))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=plate.face("bottom"))