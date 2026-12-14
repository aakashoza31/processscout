import sand3d as s3d
import math

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
MATERIAL_THICKNESS = 8.0
EXTRUDE_LENGTH = 20.0
CHAMFER_DISTANCE = 0.5
BOSS_RADIUS = 10.0
BOSS_HEIGHT = EXTRUDE_LENGTH
COUNTERSINK_DIAMETER = 5.0
SCREW_DIAMETER = 3.0
HOLE_SPACING = 20.0
HOLE_COUNT_PER_LEG = 3
COUNTERSINK_ANGLE = 82.0
COUNTERSINK_DEPTH = (COUNTERSINK_DIAMETER - SCREW_DIAMETER) / 2 / math.tan(math.radians(COUNTERSINK_ANGLE) / 2)

base = s3d.extrude("bracket", s3d.poly([(-18, -39), (12, -39), (12, 33), (4, 33), (4, -31), (-18, -31)]), EXTRUDE_LENGTH)
s3d.chamfer(base, CHAMFER_DISTANCE)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), x=-14, y=-35)
s3d.join(base, boss)
s3d.hole(base, SCREW_DIAMETER, depth=EXTRUDE_LENGTH, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[s3d.Frame((-10, -39, 10), normal=(0, 1, 0)), s3d.Frame((10, -39, 10), normal=(0, 1, 0)), s3d.Frame((-18, -31, 10), normal=(1, 0, 0)), s3d.Frame((-18, -11, 10), normal=(1, 0, 0)), s3d.Frame((-18, 9, 10), normal=(1, 0, 0))])